import random

mylist = ["rock","paper","scissors"]

computer_choice = random.choice(mylist)

print("Welcome to the rock, paper, scissors game. ")
user_choice = input("Make your selection: ")

if user_choice not in mylist:
    print("Wrong selection, try again. ")
else:
    print("Users choice:", user_choice)
    print("Computers choice:", computer_choice)

    if user_choice == computer_choice:
        print("It's a tie.")
    elif user_choice == 'rock' and computer_choice == 'scissors':
        print('You won')
    elif user_choice == 'scissors' and computer_choice == 'paper':
        print('You won')
    elif user_choice == 'paper' and computer_choice == 'rock':
        print('You won')
    else:
        print("Computer won")