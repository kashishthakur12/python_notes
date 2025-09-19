#write a program to format the following letter using escape sequence characters.
letter = '''Dear <|Name|>,\n you are selected!\tcongratulation\\\n<|Date|>'''
            
print(letter.replace("<|Name|>","kashish").replace("<|Date|>","24 september 2025"))           