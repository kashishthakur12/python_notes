# A list contains the multilpication table of 7.write a program to convert 
# it to vertical string of same munbers.

table = [str(7*i) for i in range(1,11)]

s="\n".join(table)
print(s)