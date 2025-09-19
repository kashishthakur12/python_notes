#write a program using function to find greatest value in three values

def greatest(a,b,c):
    if(a>b and a>c):
     return a
    elif(b>a and b>c):
     return b
    elif(c>a and c>b):
        return c
    
a=4
b=1
c=6

print(greatest(a,b,c))    
    