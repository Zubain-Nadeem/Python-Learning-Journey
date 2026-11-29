# Guess The Perfect Number 

import random

random_number = random.randrange(1 , 200)
user_number = -1
guesses = 1 

while (user_number != random_number):
    
    user_number = int(input("Enter The Number : "))
    
    if(user_number > random_number):
        print("Lower Number Please")
        guesses += 1
        
    elif(user_number < random_number):
        print("Higher Number Please")
        guesses += 1
    

print(f'You Find the Number {random_number} Correctly in {guesses} Guesses .')
    