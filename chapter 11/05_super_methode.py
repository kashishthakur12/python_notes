class Employee:
    def __init__(self):
           print("constructer of Employee")  
    a=1
    
class Programmer(Employee):
    def __init__(self):
        super().__init__()
        print("constructer of programmer")  
    b=2
    
class Manager(Programmer): 
    def __init__(self):
        super().__init__()
        print("constructer of Manager")   
    c=3
    
#o=Employee()
#print(o.a)#prints the a   attribute     
#print(0.b)show an error as there is no attribute in employee class

o = Programmer()
print(o.a,o.b)

# o=Manager()
# print(o.a,o.b,o.c)     