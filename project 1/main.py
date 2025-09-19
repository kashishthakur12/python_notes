''' 
0=rock
1=paper
2=sisser
 
 '''
import random
computer = random.choice([0,1,2])
youstr = input("enter your choice(r for rock,s for scissors,p for paper) :")
youDict = {"r" :0,"p" : 1 , "s" :2} 
reverseDict = {0 : "rock" , 1 :"paper" , 2 : "scissors"} 
you=youDict[youstr] 

print(f"you choose {reverseDict[you]} \n computer choose{reverseDict[computer]}")

if(computer == you):
    print("its a draw")
    
else:
    if(computer == 2 and you == 1):
        print("you loose")    
    elif(computer == 2 and you == 0):
        print("you win")      
    elif(computer == 1 and you == 2):
        print("you win")    
    elif(computer == 0 and you == 1):
        print("you loose")    
    elif(computer == 1 and you == 0):
        print("you win")    
    elif(computer == 0 and you == 2):
        print("you loose")    
    else:
        print("something went wrong!")  
 