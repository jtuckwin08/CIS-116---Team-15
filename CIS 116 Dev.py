def pass_details(password):
    site = str(input("Enter the site name for this password: "))
    username = str(input("Enter your username: "))
    password_length = int(input("Enter password length: "))
    symbols = str(input("Include symbols? (y/n): "))
    numbers = str(input("include numbers? (y/n): "))
    password["site"] = site
    password["username"] = username
    password["password_length"] = password_length
    password["symbols"] = symbols
    password["numbers"] = numbers
    password["final"] = ""

import random
choice = str(input("Enter G to generate a password, or L to list/search saved passwords, or Q to quit: "))
while choice.upper() != "Q":
    if choice.upper() == "G":
        password = {}
        print()
        pass_details(password)
        if password["symbols"] == "y" and password["numbers"] == "n":
            character_pool = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%&" # password charactor pools
        elif password["symbols"] == "n" and password["numbers"] == "n":
            character_pool = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
        elif password["symbols"] == "n" and password["numbers"] == "y":
            character_pool = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
        else:
            character_pool = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%&"
            for i in range(password["password_length"]):
                password["final"] += random.choice(character_pool)
                print(password)
                file = open("passwords.txt", "a")
                #file.write(f"Site: {password["site"]} | Username: {password["username"]} | Password: {password["final"]}")
                file.close()

    elif choice.upper() == "L":
        site_name = input("Enter the site name or enter 'A' to get all the passwords list: ")
        if site_name.upper() == "A":
            file = open("passwords.txt", "r")
            content = file.read()
            print(content)
            file.close()
        else:
            file = open("passwords.txt", "r")
            found = False
            for line in file:
                if site_name.lower() in line.lower():
                    print(line)
                    found = True
                if found == False:
                    print("no matching entries found.")
                    file.close()
    choice = str(input("Enter G to generate a password, or L to list/search saved passwords, or Q to quit: "))
#while loop
#functions
#lists
