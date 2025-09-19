'''
for n=3

***
* *
***
'''


    
n = int(input("Enter the number: "))

for i in range(1, n+1):
    if i == 1 or i == n:  # Print full row of stars for the first and last row
        print("*" * n)
    else:  # Print hollow rows
        print("*" + " " * (n-2) + "*")
