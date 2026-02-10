import time_date
import maths
import random_data
import unique_id
import files
import explore

while True:
    print("1. Date and Time")
    print("2. Maths")
    print("3. Random Data")
    print("4. Unique ID")
    print("5. File Handling")
    print("6. Explore Module")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        time_date.menu()
    elif choice == "2":
        maths.menu()
    elif choice == "3":
        random_data.menu()
    elif choice == "4":
        unique_id.show()
    elif choice == "5":
        files.menu()
    elif choice == "6":
        explore.menu()
    elif choice == "7":
        print("Program ended")
        break
    else:
        print("Wrong choice")
