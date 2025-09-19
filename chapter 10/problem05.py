#write a class "TRAIN" which has methode to book your ticket.
#get status(no.of seat) anf get information of train running under indian railways.

from random import randint
class train:
    
    def __init__(self,trainNo):
        self.trainNo = trainNo
        
    def book(self,fro,to):
        print(f"ticket is booked in train no:{self.trainNo} from {fro} to {to} ")
        
    def getstatus(self):
        print (f"train no: {self.trainNo} is running on time") 
        
    def getFare(self,fro,to):
        print(f"ticket fare in train no: {self.trainNo} from {fro} to {to} is {randint(222,5555)}") 
        
t=train(12399)
t.book  ("rampur","delhi")
t.getstatus()
t.getFare("rampur","delhi")                