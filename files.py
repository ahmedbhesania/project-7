def menu():
    print("1. Write to file")
    print("2. Read file")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter file name: ")
        data = input("Enter text: ")
        f = open(name, "w")
        f.write(data)
        f.close()
        print("Data saved")

    elif choice == "2":
        name = input("Enter file name: ")
        f = open(name, "r")
        print("File content:")
        print(f.read())
        f.close()

    else:
        print("Wrong choice")
