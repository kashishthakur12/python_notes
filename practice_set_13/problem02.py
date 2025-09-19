# write a program to input name,marks,phone number of a student and
# format it using the format function like below:
name = input("enter name: ")
marks = int(input("enter marks: "))
phone = int(input("phone number: "))

s = "The name of the student is {}, his marks are {} and phone number is {}".format(name, marks, phone)

print(s)
