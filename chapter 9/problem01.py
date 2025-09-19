#write a program to read the text from given file'poem.txt' and find out wheather it contain the word 'twinkle'
f=open("poem.txt")
data=f.read ()
print(data.count("twinkle"))
f.close()