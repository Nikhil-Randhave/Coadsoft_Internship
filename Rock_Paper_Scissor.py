import random

choices = ["rock", "paper", "scissors"]


def decide_winner(player, system):
    if player == system:
        return "draw"
    if player == "rock" and system == "scissors":
        return "player"
    if player == "paper" and system == "rock":
        return "player"
    if player == "scissors" and system == "paper":
        return "player"
    return "computer"


print("---- Rock Paper Scissors ----")

while True:
    user_choice = input("Enter rock/paper/scissors: ").lower()

    if user_choice not in choices:
        print("Wrong input!\n")
        continue

    comp_choice = random.choice(choices)
    print("Computer selected:", comp_choice)

    result = decide_winner(user_choice, comp_choice)

    if result == "draw":
        print("Match Draw!\n")
    elif result == "player":
        print("You Won!\n")
    else:
        print("Computer Won!\n")

    again = input("Continue playing? (y/n): ").lower()
    if again != "y":
        print("Game Over")
        break
