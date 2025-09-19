#write a program to print multiplication table of given number using while loop

i=1
a=int(input("enter the number:"))

while(i<11):
    print(f"{a} X {i} = {a*i}")
    i=i+1
