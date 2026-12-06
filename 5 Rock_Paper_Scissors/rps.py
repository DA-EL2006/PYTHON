import random

choices = ["rock", "paper", "scissors"]
while True:
    computer = random.choice(choices)
    guess = input("Enter your guess here: ")

    if computer == guess:
        print("--------")
        print("REPLAY")
        print("--------")
        
    elif computer == "rock" and guess == "scissors":
        print("--------------------------")
        print("Computer Wins, Play again")
        print("--------------------------")
        
    elif computer == "scissors" and guess == "rock":
        print("--------------------------")
        print("You Win, Play again")
        print("--------------------------")
        
    elif computer == "rock" and guess == "paper":
        print("--------------------------")
        print("You Win, Play again")
        print("--------------------------")
        
    elif computer == "paper" and guess == "rock":
        print("--------------------------")
        print("Computer Wins, Play again")
        print("--------------------------")
        
    elif computer == "paper" and guess == "scissors":
        print("--------------------------")
        print("You Win, Play again")
        print("--------------------------")
        
    elif computer == "scissors" and guess == "paper":
        print("--------------------------")
        print("Computer Wins, Play again")
        print("--------------------------")
        
    else: 
        print("--------------------------")
        print("Invalid choice")
        print("--------------------------")
        