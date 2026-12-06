def greet(name):
    if not name.strip():
        print("Hello, stranger!")
    else:
        print("Hello, " + name + "!")

user = input("Enter your name: ")
greet(user)