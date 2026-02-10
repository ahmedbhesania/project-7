import math

def menu():
    print("1. Factorial")
    print("2. Area of Circle")

    choice = input("Enter choice: ")

    if choice == "1":
        n = int(input("Enter number: "))
        print("Factorial:", math.factorial(n))

    elif choice == "2":
        r = float(input("Enter radius: "))
        print("Area of circle:", math.pi * r * r)

    else:
        print("Wrong choice")
