import os

CONTACTS_FILE = "contacts.txt"

CONTACTS_FILE = "contacts.txt"

def add_contact(name, phone):
    try:
        with open(CONTACTS_FILE, "a") as f:
            f.write(f"{name},{phone}\n")
        print("Contact added successfully!")
    except Exception as e:
        print("Error:", e)

def view_contacts():
    try:
        with open(CONTACTS_FILE, "r") as f:
            contacts = f.readlines()
            if not contacts:
                print("No contacts found.")
                return
            for contact in contacts:
                name, phone = contact.strip().split(",")
                print(f"Name: {name}, Phone: {phone}")
    except FileNotFoundError:
        print("Contacts file not found.")
    except Exception as e:
        print("Error:", e)

def search_contact(name):
    try:
        with open(CONTACTS_FILE, "r") as f:
            contacts = f.readlines()
            found = False
            for contact in contacts:
                cname, phone = contact.strip().split(",")
                if cname.lower() == name.lower():
                    print(f"Found -> Name: {cname}, Phone: {phone}")
                    found = True
            if not found:
                print("Contact not found.")
    except FileNotFoundError:
        print("Contacts file not found.")
    except Exception as e:
        print("Error:", e)

def main():
    while True:
        print("\n--- Contact Book ---")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter name: ")
            phone = input("Enter phone: ")
            add_contact(name, phone)
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            name = input("Enter name to search: ")
            search_contact(name)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
