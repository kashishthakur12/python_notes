#write  a program to calculate the factorize by using for loop
#5!=1X2X3X4X5.

n=int(input("enter the number:"))
product=1
for i in range(1,n+1):
    product=product*i
print(f"the factorial of {n} is  {product}")#The f before the string indicates an f-string (formatted string literal) in Python.

#Why are we using f?
#The f allows us to embed variables directly inside the string using curly braces {}. This makes the code more readable and concise.    