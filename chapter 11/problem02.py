#create a class 'pets' form a class 'animals' and further create a class 'dog' from 'pets'.add a method 'bark'to class 'dog'
class Animals:
   pass
class Pets(Animals) :
    pass
               
class Dog(Pets):
    @staticmethod
    def bark():
        print("bow,bow!!!!!!!!!!!11")
    pass 

d  =Dog()
d.bark()
