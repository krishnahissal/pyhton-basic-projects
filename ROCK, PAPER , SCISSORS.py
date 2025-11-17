
print("HELLO!");

X = input("enter your name!")

x = str(X);

print(f"HEY!! {x} Let's play ROCK,PAPER,SCISSORS")

y = input("ENTER YOUR INPUT:");


import random

s = ["rock","paper","scissors"]
w = random.choice(s)
print(f"computer output: {w} ")

if y == w:
    print("it's a tie!")
elif y == "rock" and w == "paper":
    print("paper covers rock! YOU LOST")
elif y == "rock" and w == "scissors" :
    print("ROCK destroys scissors! YOU WON")
elif y == "paper" and w =="rock":
    print("paper covers rock! YOU WON")
elif y == "paper" and w =="scissors":
    print("scissors cut paper! YOU lost")
elif y == "scissors" and w =="paper":
    print("scissors cut paper! YOU won")
elif y == "scissors" and w =="rock":
    print("rock destroys scissors YOU won")