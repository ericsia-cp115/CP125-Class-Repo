#Programmer name: Ericsia Lee Yi Yi
#Write a Python program that lets a user log in to an ATM using a PIN.

def login(pin):

    pin = int(input("Enter PIN:"))
    i=1
    while i <= 3:
        pin = int(input("Enter PIN:"))
        i = i + 1

        if pin == "1234":
            return "Access granted"

        else:
            return "Wrong PIN"

    return "Account locked"

print (login(1234))