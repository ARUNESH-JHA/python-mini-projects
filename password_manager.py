import random
import string

passwords = {}

# load existing passwords from file
try:
    with open("passwords.txt", "r") as file:
        for line in file:
            # "gmail:abc123" -> split at the first ":" -> ["gmail", "abc123"]
            website, password = line.strip().split(":", 1)
            # store in dictionary: key = website, value = password
            passwords[website] = password
except FileNotFoundError:
    pass  # first run: file doesn't exist yet, so just start with empty dictionary


def save_passwords():
    # rewrite the whole file so updates/deletes are saved too
    with open("passwords.txt", "w") as file:
        for site, password in passwords.items():
            file.write(f"{site}:{password}\n")


def generate_password():
    chars = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(chars) for _ in range(8))
    return password


while True:
    print("\n------ PASSWORD MANAGER APP ------")
    print("1. Add Password")
    print("2. View Password")
    print("3. Generate Password")
    print("4. Update Password")
    print("5. Delete Password")
    print("6. Exit")
    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        site = input("Enter website name: ")
        if site in passwords:
            print(f"{site} already exists. Use Update (4) to change it.")
            continue
        password = input("Enter password: ")
        passwords[site] = password
        save_passwords()
        print(f"Password for {site} added successfully.")

    elif choice == "2":
        if not passwords:
            print("No passwords found.")
        else:
            for site, password in passwords.items():
                print(f"Website: {site}, Password: {password}")

    elif choice == "3":
        new_password = generate_password()
        print(f"Generated Password: {new_password}")

    elif choice == "4":
        site = input("Enter website name to update: ")
        if site in passwords:
            new_password = input("Enter new password: ")
            passwords[site] = new_password
            save_passwords()
            print(f"Password for {site} updated successfully.")
        else:
            print(f"No password found for {site}.")

    elif choice == "5":
        site = input("Enter website name to delete: ")
        if site in passwords:
            del passwords[site]
            save_passwords()
            print(f"Password for {site} deleted successfully.")
        else:
            print(f"No password found for {site}.")

    elif choice == "6":
        print("Exiting...")
        break

    else:
        print("Invalid choice. Please enter a number between 1 and 6.")
