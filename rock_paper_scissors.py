# rock_paper_scissors.py - Client 11
import random

def start_game():
    print("◆◆◆◆◆")
    print("Welcome to the Rock, Paper, Scissors Game!")
    print("◆◆◆◆◆")
    
    options_list = ["rock", "paper", "scissors"]
    
    while True:
        # Accept student friendly keyboard inputs
        user_choice = input("Choose rock, paper, or scissors (or enter 'stop' to close): ").strip().lower()
        
        if user_choice == 'stop':
            print("Game terminated. Thank you for playing!")
            break
            
        if user_choice not in options_list:
            print("Selection error. Please check your spelling and try again.\n")
            continue
            
        # Let the computer make a choice
        computer_pick = random.choice(options_list)
        print("Your Selection: " + user_choice)
        print("Computer Selection: " + computer_pick)
        
        # Simple logical checks to determine game outcomes
        if user_choice == computer_pick:
            print("Result: This round is a draw match!")
        elif (user_choice == "rock" and computer_pick == "scissors") or \
             (user_choice == "scissors" and computer_pick == "paper") or \
             (user_choice == "paper" and computer_pick == "rock"):
            print("Result: Excellent! You beat the computer!")
        else:
            print("Result: The computer wins this round.")
        print("◆◆◆◆◆\n")

if __name__ == '__main__':
    start_game()
