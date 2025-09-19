#write a recursive function to calculate the sum of first n number
''' 
sum(1)=1
sum(2)=2+1
sum(3)=3+2+1
sum(4)=4+3+2+1
sum(5)=5+4+3+2+1
sum(n)=5+4+3+2+1........n

sum(n)=sum(n-1) + n
'''
def sum(n):
    if(n==1):#base condition use for recursion because of recursion loop mai na chala jaye 
        return 1
    
    return sum(n-1) + n

n=int(input("enter the number:"))
print(f"{sum(n)}")