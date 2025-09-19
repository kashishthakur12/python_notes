#write a program to accepte marks of 6 students and display them in a sorted manner.
marks =[]
m1 = int(input("enter the marks of english:"))
marks.append(m1)
m2 = int(input("enter the marks of hindi:"))
marks.append(m2)
m3 = int(input("enter the marks of maths:"))
marks.append(m3)
m4 = int(input("enter the marks of computer:"))
marks.append(m4)
m5 = int(input("enter the marks of sst:"))
marks.append(m5)
m6 = int(input("enter the marks of science:"))
marks.append(m6)

marks.sort()
print(marks)
