#write a program to input name,marks and phone number
# of a student and format it using the format function like below:
name = input("enter your name:")
marks = input("enter your marks:")
phone_no = input("enter your phone_no:")

template = "the name of the student is {}, his marks is {} , and the phonw no. is {} ."
output = template.format(name,marks,phone_no)
print(output)
