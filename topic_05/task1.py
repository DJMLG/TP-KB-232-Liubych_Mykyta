import random

signs = ["rock", "scissor", "paper"]

def getWinner(userSign, computerSign):
    if userSign == computerSign:
        return "Draw"
    if (userSign == "rock" and computerSign == "scissor") or (userSign == "scissor" and computerSign == "paper") or (userSign == "paper" and computerSign == "rock"):
        return "You won"
    return "Computer won"

userSign = input("Choose rock, scissor or paper: ")
if userSign in signs:
    computerSign = random.choice(signs)
    print("Computer choice:", computerSign)
    print(getWinner(userSign, computerSign))
else:
    print("Wrong sign")
