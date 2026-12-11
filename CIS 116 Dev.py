import random


def load_passwords():
    passwords = []

    try:
        file = open("passwords.txt", "r")

        for line in file:
            details = line.strip().split("|")

            if len(details) == 3:
                password = {
                    "site": details[0],
                    "username": details[1],
                    "final": details[2]
                }
                passwords.append(password)

        file.close()

    except FileNotFoundError:
        print("No saved passwords found yet.")

    return passwords


def save_passwords(passwords):
    file = open("passwords.txt", "w")

    for password in passwords:
        file.write(
            password["site"] + "|" +
            password["username"] + "|" +
            password["final"] + "\n"
        )

    file.close()


def pass_details():
    site = input("Enter the site name: ")
    username = input("Enter your username: ")

    while True:
        try:
            password_length = int(input("Enter password length (8-50): "))

            if password_length >= 8 and password_length <= 50:
                break
            else:
                print("Password length must be between 8 and 50.")

        except ValueError:
            print("Please enter a number.")

    while True:
        symbols = input("Include symbols? (y/n): ").lower()

        if symbols == "y" or symbols == "n":
            break
        else:
            print("Please enter y or n.")

    while True:
        numbers = input("Include numbers? (y/n): ").lower()

        if numbers == "y" or numbers == "n":
            break
        else:
            print("Please enter y or n.")

    password = {
        "site": site,
        "username": username,
        "password_length": password_length,
        "symbols": symbols,
        "numbers": numbers,
        "final": ""
    }

    return password


def pass_generator(passwords):
    password = pass_details()

    character_pool = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

    if password["symbols"] == "y":
        character_pool += "!@#$%&"

    if password["numbers"] == "y":
        character_pool += "1234567890"

    for i in range(password["password_length"]):
        password["final"] += random.choice(character_pool)

    passwords.append(password)

    save_passwords(passwords)

    print()
    print("Your password is:", password["final"])
    print("Password saved!")
    print()


def pass_list(passwords):
    if len(passwords) == 0:
        print("There are no saved passwords.")
        return

    site_name = input(
        "Enter a site name or enter 'A' to see all passwords: "
    )

    found = False

    for password in passwords:
        if site_name.upper() == "A" or site_name.lower() in password["site"].lower():
            print("Site:", password["site"])
            print("Username:", password["username"])
            print("Password:", password["final"])
            print()
            found = True

    if found == False:
        print("No matching entries found.")


def delete_password(passwords):
    if len(passwords) == 0:
        print("There are no passwords to delete.")
        return

    print("Saved passwords:")

    for i in range(len(passwords)):
        print(i + 1, "-", passwords[i]["site"])

    try:
        choice = int(input("Enter the number of the password to delete: "))

        if choice >= 1 and choice <= len(passwords):
            deleted = passwords.pop(choice - 1)
            save_passwords(passwords)
            print(deleted["site"], "password deleted.")

        else:
            print("That number is not on the list.")

    except ValueError:
        print("Please enter a number.")


# Main program

passwords = load_passwords()

choice = ""

while choice.upper() != "Q":

    print("----- PASSWORD MANAGER -----")
    print("G - Generate a password")
    print("L - List or search passwords")
    print("D - Delete a password")
    print("Q - Quit")

    choice = input("Enter your choice: ")

    if choice.upper() == "G":
        pass_generator(passwords)

    elif choice.upper() == "L":
        pass_list(passwords)

    elif choice.upper() == "D":
        delete_password(passwords)

    elif choice.upper() == "Q":
        print("Goodbye!")

    else:
        print("Invalid choice. Please try again.")
