# a file conyain a word "donkey" multiple time you need to write a program which replace this eord with #### by updating the same files

word = "donkey"

with open("file2.txt","r") as f:
    content =  f.read()
    
contentNew = content.replace("donkey","#########")    
with open("file2.txt","w") as f:
    f.write(contentNew)
    