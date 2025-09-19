#create a class"programmer" for storing information of few programmers in a microsoft office

class programmer:
    company= "mocrosoft"
    def __init__(self,name,salary,pincode):
        self.name=name
        self.salary=salary
        self.pincode=pincode
        
p=programmer("kasish",120000,452020)
print(p.name,p.salary,p.pincode,p.company)    

R=programmer("rohan",100000,452020)
print(R.name,R.salary,R.pincode,R.company)            