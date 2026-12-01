from activity23 import my_password, box, my_function
import os


while True:
    menu = input(f"SELECT AN OPTION: \n --> [1] my_password \n --> [2] my_function \n --> [3] box \n --> [4] Exit \n")

    if menu == "1":
        os.system('clear')
        print("===== my_password =====")
        my_password()

    elif menu == "2":
        os.system('clear')
        print("==== my_function ===== ")
        name = input("Enter your name: ")
        my_function(name)

    elif menu == "3":
        os.system('clear')
        print("===== box =====")
        size = int(input("Input your size of box: "))
        box(size)

    elif menu == "4":
        os.system('clear')
        break

    else:
        print("Error: The choice you have picked isn't included.")