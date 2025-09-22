import random

user_wins = 0
computer_wins = 0

options = ["rock" , "paper" , "scissors"]

while True:
    user_input = input("Type ROCK/PAPER/SCISSORS OR Q TO QUIT THE GAME : ").lower()
    if user_input == "q":
        break
    if user_input not in options:
        continue

    random_number = random.randint(0,2)
    
    computer_pick = options[random_number]
    print("computer picked " , computer_pick + ".")

    if user_input == "rock" and computer_pick == "scissors":
        print("YOU WON")
        user_wins = user_wins + 1
        continue 
    if user_input == "scissors" and computer_pick == "paper":
        print("YOU WON")
        user_wins = user_wins + 1 
        continue
    if user_input == "paper" and computer_pick == "rock":
        print("YOU WON")
        user_wins = user_wins + 1 
        continue
    else:
        print("You lost")
        computer_wins = computer_wins + 1 
        continue

def print_final_score():
    print("Total Wins => You:", user_wins, "Computer:", computer_wins)


print_final_score()
