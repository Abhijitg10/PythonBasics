import random

computerChoice = random.choice(['rock', 'paper', 'scissors'])
print("Computer's choice:", computerChoice)
usersChoice= input("Enter your choice:paper, rock, or scissors: ")
if usersChoice == computerChoice:
    print("It's a tie!")   
elif usersChoice == 'rock' and computerChoice == 'scissors':
    print("You win! Rock beats scissors.")
elif usersChoice == 'paper' and computerChoice == 'rock':
    print("You win! Paper beats rock.")
elif usersChoice == 'scissors' and computerChoice == 'paper':
    print("You win! Scissors beats paper.")
else:
    print("You lose! ", computerChoice, " beats ", usersChoice)
