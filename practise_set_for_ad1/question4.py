a=int(input("enter the number:"))
b=int(input("enter the number:"))
try:
    print(a/b)
except ZeroDivisionError as e :
    print("infifnite")    