def menu():
    name = input("Enter module name: ")
    try:
        module = __import__(name)
        print(dir(module))
    except:
        print("Module not found")
