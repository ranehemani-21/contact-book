import os

FILE_NAME = "contacts.txt"

# Function to add a contact
def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"{name},{phone},{email}\n")

    print("Contact added successfully!\n")


# Function to view all contacts
def view_contacts():
    if not os.path.exists(FILE_NAME):
        print("No contacts found.\n")
        return

    with open(FILE_NAME, "r") as file:
        contacts = file.readlines()

    if not contacts:
        print("No contacts to display.\n")
        return

    print("\n--- Contact List ---")
    for contact in contacts:
        name, phone, email = contact.strip().split(",")
        print(f"Name: {name}, Phone: {phone}, Email: {email}")
    print()


# Function to search for a contact
def search_contact():
    search_name = input("Enter name to search: ")

    if not os.path.exists(FILE_NAME):
        print("No contacts found.\n")
        return

    found = False
    with open(FILE_NAME, "r") as file:
        for contact in file:
            name, phone, email = contact.strip().split(",")
            if search_name.lower() in name.lower():
                print(f"\nFound Contact:")
                print(f"Name: {name}, Phone: {phone}, Email: {email}\n")
                found = True

    if not found:
        print("Contact not found.\n")


# Main menu
def main():
    while True:
        print("==== Contact Book ====")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice! Try again.\n")


if __name__ == "__main__":
    main()
