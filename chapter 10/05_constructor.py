class Employee:   
#dunder method which is automatically call
    def __init__(self,name,salary,language):#it is called dunder methode because of double underscore
        self.name=name
        self.salary=salary
        self.language=language
        
        print("i am creating an object")
        
kashish = Employee("KASHISH",1300000,"python")
print(kashish.name,kashish.salary,kashish.language)
