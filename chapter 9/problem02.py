'''the game () function in a program lets a user play a agme and return the score as an integers.
 you need to read a file 'hi-score.txt' which is either black or contain the previous hi=score.
 you need to write a prgram to update the hi- score whenever the game()function breaks the hi-score.
 '''

import random
 
def game():
    print("you are playing the game")
    score = random.randint(1,62)
    #fetching the hiscore 
    
    with open ("game.txt") as f:
        hiscore=f.read()
        if( hiscore!=""):
            hiscore = int(hiscore)
        else:
            hiscore=0
            
    print(f"your score:{score}")     
    if (score>hiscore):
        #write the high score in the file    
        with open ("game.txt","w") as f:
            f.write(str(score))
            
    return score

game()          
        
                
    
 
