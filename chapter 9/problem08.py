#write a program to copy this file 

with open("this.txt") as f:
    content=f.read()
    
with open ("cpoy_this.txt","w") as f:
    content=f.write(content)    