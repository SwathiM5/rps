import random

user_input = input('Rock, paper, or scissors: ').lower()

options = ['rock', 'paper', 'scissors']
computer_choice = random.choice(options)
print(f"You selected {user_input} and Computer selected {computer_choice}")

if user_input == 'rock' and computer_choice == 'scissors':
    print('Rock beats scissors')

elif user_input == 'scissors' and computer_choice == 'paper':
    print('scissors beats paper')

elif user_input == 'paper' and computer_choice == 'rock':
    print('paper beats Rock')

elif user_input in options:
    print("computer wins")

elif user_input == computer_choice:
    print("its tie")

else:
    print('Something went wrong')