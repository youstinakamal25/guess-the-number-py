#  second project :

import random
print("🎲  welcome to the number guessing game !")

secret_num=random.randint(1,10)
attempt=0

while True :
    guess=int(input('enter a number between (1,10)'))
    
     
    if guess < 1 or guess > 10:
        print("❌ invalid input! you must choose a number between 1 and 10")
        continue

    attempt+=1
    if guess==secret_num:
        print('correct 🥳  ! good job ')
        print (f'you have tried {attempt} ' )
        break 
    
        
        
        
    elif guess < secret_num:
        print('too low ⬇️ ! try again ')
        
        
        
        
    elif guess > secret_num:
        print('too high ⬆️ ! try again')
        
        


