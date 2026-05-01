from encryption import generate_key
from vault import add_entry, view_entries, search_entry
from utils import generate_password
from getpass import getpass

def menu():
    print("\n=== SecureCLI Vault ===")
    print("1. Add new credential")
    print("2. View all credentials")
    print("3. Search credential")
    print("4. Generate password")
    print("5. Exit")

def main():
    master_password = getpass("Enter master password: ")
    key = generate_key(master_password)

    while True:
        menu()
        choice = input("Choose an option: ")

        if choice == "1":
            site = input("Enter site: ")
            username = input("Enter username: ")
            password = getpass("Enter password: ")

            add_entry(site, username, password, key)
            print("Saved successfully.")

        elif choice == "2":
            view_entries(key)

        elif choice == "3":
            site = input("Enter site to search: ")
            search_entry(site, key)

        elif choice == "4":
            length = int(input("Password length: "))
            print("Generated:", generate_password(length))

        elif choice == "5":
            print("Goodbye.")
            break

        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()