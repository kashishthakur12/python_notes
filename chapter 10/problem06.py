#can you change the self-parameter inside a class to something else (say"harry).try changing self to "slf" or "harry" and see the effects.
from random import randint
class train:
    
    def __init__(slf,trainNo):
        slf.trainNo = trainNo
        
    def book(harry,fro,to):
        print(f"ticket is booked in train no:{harry.trainNo} from {fro} to {to} ")
        
    def getstatus(self):
        print (f"train no: {self.trainNo} is running on time") 
        
    def getFare(self,fro,to):
        print(f"ticket fare in train no: {self.trainNo} from {fro} to {to} is {randint(222,5555)}") 
        
t=train(12399)
t.book  ("rampur","delhi")
t.getstatus()
t.getFare("rampur","delhi")                        