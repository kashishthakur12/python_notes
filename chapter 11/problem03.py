#create a class'Employee' and add salery and increment propertirs to it.
#write a method'salaryAfterIncrement' method with a @property decorator with a set which changes the value of increment based on the salary.

class Employee:
    salary = 100000
    company ="ICT"
    name="kashish thakur"
    increment = 20
    
    def show(self):
        print(f"the name is {self.name} and the company is {self.company} and the salary  is {self.salary}")
        
    @property    
    def SalaryAfterIncrement(self):
        return(self.salary + self.salary *(self.increment/100))    
    
    
    #formula
    #new salary = old salary (1+increment/100)
    #new salary/old salary - 1)*100 = increment
    @SalaryAfterIncrement.setter
    def SalaryAfterIncrement(self,salary):
        self.increment = ((salary/self.salary) - 1)*100
    
e = Employee()   
e.show()
#print(e.SalaryAfterIncrement) 
e.SalaryAfterIncrement = 120000
print(e.increment)
    