import random
import string

def menu():
    print("1. Random number")
    print("2. Random password")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Random number:", random.randint(1, 100))

    elif choice == "2":
        password = ""
        for i in range(8):
            password = password + random.choice(string.ascii_letters + string.digits)
        print("Random password:", password)

    else:
        print("Wrong choice")
