import random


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
    
    
    
def pass_generator():
    try:
        file = open("passwords.txt", "w")
    except FileNotFoundError:
        print("\'Passwords\' file not found")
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
        file = open("passwords.txt", "a")
    file.write(f"\nSite: {password["site"]} | Username: {password["username"]} | Password: {password["final"]}\n")
    file.close()
    print()



def pass_list():
    site_name = input("Enter the site name or enter 'A' to get all the passwords list: ")
    try:
        file = open("passwords.txt", "r")
    except FileNotFoundError:
        print("\'Passwords\' file not found")
    if site_name.upper() == "A":
        content = file.read()
        print(content)
        file.close()
    else:
        found = False
        for line in file:
            if site_name.lower() in line.lower():
                print(line.strip())
                found = True
            if found == False:
                print("no matching entries found.")
                file.close()




choice = str(input("Enter G to generate a password, or L to list/search saved passwords, or Q to quit: "))
while choice.upper() != "Q":
    if choice.upper() == "G":
        pass_generator()
    elif choice.upper() == "L":
        pass_list()
    choice = str(input("Enter G to generate a password, or L to list/search saved passwords, or Q to quit: "))
#lists
