#write a program to open three files 1.txt,2.txt and 3.txt.
#if any of thses files are not present ,a message without exisiting the program must be printed prompting the same.
def readFile(filename):
    try:
        
        with open(filename,"r") as f:
          print(f.read())
    except FileNotFoundError:
        print(f"File {filename} is not found")    
readFile("file1.txt")        
readFile("file2.txt")        
readFile("file3.txt")        