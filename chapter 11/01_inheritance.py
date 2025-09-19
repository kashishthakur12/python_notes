class Employee:#base class or parent class
    company ="ICT"
    name="default name"
    def show(self):
        print(f"the name is{self.name} and the company is{self.company}")


#normal class        
#class programmer:
    # company = "ICT infotech"
    # def show(self):
    #     print(f"the name is{self.name} and the salary is{self.salary}")   
        
    # def show(self):
    #     print(f"the name is{self.name} and good in {self.language} language")      

#INHERITANCE

#derived class pr child and inherit class
class Programmer(Employee):#programmer ek class hai jo employee se inherit ho rahi hai
    company = "ICT infotech"
    def show(self):
        print(f"the name is{self.name} and good in {self.language} language")      


a=Employee()
b=Programmer()

print(a.company,b.company)                    