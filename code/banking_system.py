from datetime import datetime

CUSTOMERS_FILE = "customers.txt"
TRANSACTIONS_FILE = "transactions.txt"

def read_customers():
    accounts = {}
    try:
        with open(CUSTOMERS_FILE, "r") as file:
            for line in file:
                name, account_num, balance = line.strip().split(",")
                accounts[account_num] = {"name": name, "balance": float(balance)}
    except FileNotFoundError:
        pass
    return accounts

def write_customers(accounts):
    with open(CUSTOMERS_FILE, "w") as file:
        for acc, info in accounts.items():
            file.write(f"{info['name']},{acc},{info['balance']}\n")

def record_transaction(account_num, action, amount):
    with open(TRANSACTIONS_FILE, "a") as file:
        file.write(f"{datetime.now()},{account_num},{action},{amount}\n")

def make_deposit(accounts, account_num, amount):
    if account_num in accounts:
        accounts[account_num]["balance"] += amount
        record_transaction(account_num, "Deposit", amount)
        print("Deposit completed.")
    else:
        print("Account not found.")

def make_withdrawal(accounts, account_num, amount):
    if account_num in accounts:
        if accounts[account_num]["balance"] >= amount:
            accounts[account_num]["balance"] -= amount
            record_transaction(account_num, "Withdrawal", amount)
            print("Withdrawal completed.")
        else:
            print("Not enough balance.")
    else:
        print("Account not found.")

def add_account(accounts, name, account_num, balance):
    if account_num in accounts:
        print("This account number already exists.")
    else:
        accounts[account_num] = {"name": name, "balance": balance}
        print("New account created.")

accounts_data = read_customers()

while True:
    print("\n--- Simple Banking System ---")
    print("1. Open Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Show All Accounts")
    print("5. Exit")

    option = input("Select an option: ")

    if option == "1":
        name_input = input("Customer name: ")
        acc_input = input("Account number: ")
        bal_input = float(input("Initial deposit: "))
        add_account(accounts_data, name_input, acc_input, bal_input)

    elif option == "2":
        acc_input = input("Account number: ")
        amt_input = float(input("Deposit amount: "))
        make_deposit(accounts_data, acc_input, amt_input)

    elif option == "3":
        acc_input = input("Account number: ")
        amt_input = float(input("Withdrawal amount: "))
        make_withdrawal(accounts_data, acc_input, amt_input)

    elif option == "4":
        for acc, info in accounts_data.items():
            print(f"Name: {info['name']}, Account: {acc}, Balance: {info['balance']}")

    elif option == "5":
        write_customers(accounts_data)
        print("All changes saved. Exiting...")
        break

    else:
        print("Invalid option, please try again.")
