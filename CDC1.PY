#conditional statements

#simple if 

a = 10

if a > 5:
    print("a is greater than 5")


    a = 10

#if else 

a = 5

if a > 5:
    print("a is greater than 5")

#elif else 
a = 5

if a > 5:
    print("a is greater than 5")
elif a == 5:
    print("a is equal to 5")
else:
    print("a is not greater than 5")

# program to check weather a number is odd or even 

number = int(input("enter a number: "))
if number % 2 == 0:
    print("the number is even")
else:
    print("the number is odd")

    # program to check if a number is positive, negative or zero
    number = int(input("enter a number: "))
    if number > 0:
        print("the number is positive")
    elif number < 0:
        print("the number is negative")
    else:
        print("the number is zero")
        