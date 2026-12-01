from getpass import getpass

def my_function(name):
    print("Hello " + name)

def my_password():
    print("===== SIGN UP =====")
    newuser = input("Create username: ")
    newpass = getpass("Create password: ")

    print("\n===== LOG IN =====")
    uname = input("Input your username: ")
    loginattempt = 0
    islogin = False

    while islogin == False:
        pword = getpass("Input your password: ")
        loginattempt += 1

        if uname == newuser and pword == newpass:
            print("User logged in!")
            print("Total attempt:", loginattempt)
            islogin = True

        else:
            print("Incorrect password")
            print("Total attempt:", loginattempt)
            print("Try again.\n")

def box(size):
    for x in range (0, size):
        for y in range (0, size ):
            if x == 0 or y == 0 or x == size -1 or y == size -1 :
                print("*" ,end = " ")
            else:
                print(" " ,end = " ")
        print()