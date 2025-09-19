f=open("file.txt")
print=f.read()
f.close()

#you can write the same statement by using (with statement)

with open("file.txt") as f:
    print = (f.read())
    
#In (WITH STATEMENT) you don't have to explicity close file    