class Employee:#base class or parent class
    company ="ICT"
    name="default name"
    def show(self):
        print(f"the name of the employee is {self.name} and the company is {self.company}")


class Coder:
    language = "python"
    def printlanguage(self):
        print(f"out of the all language here is your language:{self.language}")

#derived class pr child and inherit class
class Programmer(Employee,Coder):#programmer ek class hai jo employee se inherit ho rahi hai
    company = "ICT infotech"
    def showlanguage(self):
        print(f"the name is {self.company} and good in {self.language} language")      


a=Employee()
b=Programmer()

b.show()
b.printlanguage()
b.showlanguage()
              