
class Employee:   
    salary=120000
    language = "python"#this is the class attribute 
    
kashish = Employee()   
kashish.name = "KASHISH" #this is an object attribute
print(kashish.name,kashish.language,kashish.salary)    

stuti = Employee()  
stuti.name = "STUTI"  
print(stuti.name,stuti.language,stuti.salary)    

#here name is object instance attribute and salary and language are class atribute
#as they directly belong to the class.