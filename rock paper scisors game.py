import random

choices = ['rock', 'paper', 'scissors']

guess_number = int(input("Enter the number of times you want to go: "))

guessed_times = 0

user_score = 0

computer_score = 0


while guessed_times < guess_number:
    computer_guess = random.choice(choices)
    
    user_guess = input("Enter your guess (rock or paper or scissors): ")
    
    if user_guess == "rock" and computer_guess == "scissors":
        print("You won!")
        user_score += 1
        guessed_times +=1    
        
    elif user_guess == "scissors" and computer_guess == "paper":
        print("You won!")
        user_score += 1
        guessed_times +=1    
        
    elif user_guess == "paper" and computer_guess == "rock":
        print("You won!")
        user_score += 1
        guessed_times +=1    
        
    elif user_guess == computer_guess:
        print("It's a tie!")
        user_score +=1
        computer_score +=1
        guessed_times +=1    
        
    else:
        print("You lose!")
        guessed_times +=1
        computer_score += 1     
        
        
print(user_score)
print(computer_score)
if user_score > computer_score:
    print("You won overall!")
elif user_score < computer_score:
    print("You lose overall!")
else:
    print("It's a tie!")