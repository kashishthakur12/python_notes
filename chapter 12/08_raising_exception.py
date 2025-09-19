#we cannot use zero in python as a division.that whe are using raising exception.they give me a customized error.
#raise program ko craise krta hai.
a=int(input("enter a number :"))
b=int(input("enter a second number :"))

if(b == 0):
    raise ZeroDivisionError("hey our program is not mean to divide numbers by zero")
else:
    print(f"the division a/b is {a/b}")
