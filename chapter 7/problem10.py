#write a program to print reverse multiplication table of given number using for loop

a=int(input("enter the number:"))
for i in range(1,11):
    print(f"{a} X {11-i}={a*(11-i)}")