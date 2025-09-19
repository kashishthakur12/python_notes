'''
for n=3

  *
 ***
*****
'''


    
n = int(input("Enter the number: "))
for i in range(1, n+1):
    print(" " * (n - i), end="")  # Correct spacing
    print("*" * (2 * i - 1))  # Printing odd number of stars
    