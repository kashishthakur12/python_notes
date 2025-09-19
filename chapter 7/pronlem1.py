#write a program to print multiplication table of given number using for loop

# for i in range(3,33,3):
#     print(i) 

a=int(input("enter the number:"))
for i in range(1,11):
    print(f"{a} X {i}={a*i}")