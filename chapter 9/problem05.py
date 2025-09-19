#repeat program 4 for a list pf such words to be censored.
words =[ "donkey","good","bad","nice"]
symbols = ["#", "@", "!", "*"]  # Corresponding symbols for each word

with open("file2.txt","r") as f:
    content =  f.read()
    
# Replace each word with corresponding symbol repeated to match word length
for word, symbol in zip(words, symbols):
    content = content.replace(word, symbol * len(word))
    

with open("file2.txt","w") as f:
    f.write(content)
    
    
    
   