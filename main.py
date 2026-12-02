import json
import os
import random
import string

FILE_NAME = "passwords.json"


def generate_password(length=12):
    """Generates a random password using letters, digits, and symbols."""
    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    password = ""
    for _ in range(length):
        password += random.choice(characters)
    return password


def load_passwords():
    """Loads saved passwords from a JSON file if it exists."""
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}


def save_passwords(passwords):
    """Saves the passwords dictionary to a JSON file."""
    with open(FILE_NAME, "w") as file:
        json.dump(passwords, file, indent=4)


def main():
    passwords = load_passwords()

    while True:
        print("\n--- Simple Password Manager ---")
        print("1. Generate a Password")
        print("2. Add a New Account")
        print("3. View a Saved Account")
        print("4. View All Saved Websites")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            length = int(input("Enter password length (e.g., 12): "))
            print("Generated Password:", generate_password(length))

        elif choice == "2":
            website = input("Enter website/app name: ").lower()
            username = input("Enter username/email: ")
            auto = input("Generate a password automatically? (y/n): ").lower()

            if auto == "y":
                password = generate_password()
                print("Generated Password:", password)
            else:
                password = input("Enter your password: ")

            passwords[website] = {"username": username, "password": password}
            save_passwords(passwords)
            print("Account saved!")

        elif choice == "3":
            website = input("Enter website/app name to search: ").lower()
            if website in passwords:
                print("Username:", passwords[website]["username"])
                print("Password:", passwords[website]["password"])
            else:
                print("Website not found.")

        elif choice == "4":
            if passwords:
                print("Saved websites:", ", ".join(passwords.keys()))
            else:
                print("No accounts saved yet.")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
