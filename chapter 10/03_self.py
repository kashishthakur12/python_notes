
class Employee:   
    salary=120000
    language = "python"#this is the class attribute 


    def getInfo(self):
        print(f"the language is {self.language}.and the saalary is {self.salary}")
        
kashish = Employee()   
kashish.name = "KASHISH" #this is an object attribute
kashish.language="java"#this is an instance attribute
#print(kashish.name,kashish.language,kashish.salary) 
kashish.getInfo()
#Employee.getInfo(harry)....function is automatically convert in this format
#in this code their are two language but firstly print a instance object   
