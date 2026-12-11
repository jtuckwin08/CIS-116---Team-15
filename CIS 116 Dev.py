
#Adds random library for password generation
import random

#Loads passwords from 'passwords.txt' file and returns a list of dictionaries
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

#Saves passwords to 'passwords.txt' file
def save_passwords(passwords):
    file = open("passwords.txt", "w")

    for password in passwords:
        file.write(
            password["site"] + "|" +
            password["username"] + "|" +
            password["final"] + "\n"
        )
    file.close()

#Gets password details to gernerate password and returns a dictionary with the details
def pass_details():
    site = input("Enter the site name: ")
    username = input("Enter your username: ")

    #Loops until user enters a number for password length
    valid = False
    while valid == False:
        try:
            password_length = int(input("Enter password length: "))
            if password_length > 0:
                valid = True
            else:
                print("Please enter a number greater than 0.")
        except ValueError:
            print("Please enter a number.")

    #Loops until user enters valid input: y or n for symbols and number charaters
    valid = False
    while valid == False:
        symbols = input("Include symbols? (y/n): ").lower()
        if symbols == "y" or symbols == "n":
            valid = True
        else:
            print("Please enter y or n.")

    valid = False
    while valid == False:
        numbers = input("Include numbers? (y/n): ").lower()
        if numbers == "y" or numbers == "n":
            valid = True
        else:
            print("Please enter y or n.")

    #Returns full details of password an details to generate password
    password = {
        "site": site,
        "username": username,
        "password_length": password_length,
        "symbols": symbols,
        "numbers": numbers,
        "final": ""
        }

    return password

#Generates a password based on details from pass_details() and stores in list of dictionaries
def pass_generator(passwords):
    password = pass_details()
    character_pool = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

    #Checks from details for pool of characters to make password
    if password["symbols"] == "y":
        character_pool += "!@#$%&"
    if password["numbers"] == "y":
        character_pool += "1234567890"

    for i in range(password["password_length"]):
        password["final"] += random.choice(character_pool)

    passwords.append(password)
    save_passwords(passwords)

    #Displays generated password
    print()
    print("Your password is:", password["final"])
    print("Password saved!")
    print()

#Lists all saved passwords or searches for site name and displays details
def pass_list(passwords):
    if len(passwords) == 0:
        print("There are no saved passwords.")
        return

    site_name = input(
        "Enter a site name or enter 'A' to see all passwords: "
    )

    found = False

    #Loops through list of password and checks if name matches, then displays details
    for password in passwords:
        if site_name.upper() == "A" or site_name.lower() in password["site"].lower():
            print("Site:", password["site"])
            print("Username:", password["username"])
            print("Password:", password["final"])
            print()
            found = True

    if found == False:
        print("No matching entries found.")

#Gives user option to delete password from 'passwords.txt' file
def delete_password(passwords):
    #Checks if password list is empty
    if len(passwords) == 0:
        print("There are no passwords to delete.")
        return

    print("Saved passwords:")

    #Lists all passwords with number to delete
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
#Begins by loading passwords initializing string to ask their choice
passwords = load_passwords()
choice = ""

#Loop continues until users chooses to quit
while choice.upper() != "Q":
    print("----- PASSWORD MANAGER -----")
    print("G - Generate a password")
    print("L - List or search passwords")
    print("D - Delete a password")
    print("Q - Quit")

    choice = input("Enter your choice: ")

    #Options for user: Generate password, List passwords, Delete password, or Quit
    if choice.upper() == "G":
        pass_generator(passwords)

    elif choice.upper() == "L":
        pass_list(passwords)

    elif choice.upper() == "D":
        delete_password(passwords)

    elif choice.upper() == "Q":
        print("Goodbye!")

    #Checks for invalid input and asks user to try again
    else:
        print("Invalid choice. Please try again.")
