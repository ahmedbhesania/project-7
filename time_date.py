import datetime
import time

def menu():
    print("1. Current date and time")
    print("2. Difference between two dates")
    print("3. Stopwatch")

    choice = input("Enter choice: ")

    if choice == "1":
        print(datetime.datetime.now())

    elif choice == "2":
        d1 = input("Enter first date (YYYY-MM-DD): ")
        d2 = input("Enter second date (YYYY-MM-DD): ")
        date1 = datetime.datetime.strptime(d1, "%Y-%m-%d")
        date2 = datetime.datetime.strptime(d2, "%Y-%m-%d")
        diff = date2 - date1
        print("Difference in days:", abs(diff.days))

    elif choice == "3":
        input("Press Enter to start")
        start = time.time()
        input("Press Enter to stop")
        end = time.time()
        print("Time taken:", round(end - start, 2), "seconds")

    else:
        print("Wrong choice")
