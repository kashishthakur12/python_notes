#static method is a decorator
#in this methode we cannot give self command
class Employee:   
    salary=120000
    language = "python"#this is the class attribute 


    def getInfo(self):
        print(f"the language is {self.language}.and the saalary is {self.salary}")
    
    @staticmethod
    def greet():
        print("good morning")
            
kashish = Employee()   
print(kashish.name,kashish.language,kashish.salary) 
kashish.getInfo()