import random

computer = random.choice([1, -1, 0])
you = input("Enter your choice (s for snake, w for water, g for gun): ")

choices = {
    "s": 1,
    "w": -1,
    "g": 0
}

reverse = {
    -1: "water",
    1: "snake",
    0: "gun"
}

if you not in choices:
    print("Invalid choice!")
else:
    user = choices[you]

    print(f"You chose {reverse[user]}\ncomputer chose {reverse[computer]}")

    if computer == user:
        print("Draw!")
    elif (computer == -1 and user == 1):
        print("You win!")
    elif (computer == -1 and user == 0):
        print("You lose!")
    elif (computer == 1 and user == -1):
        print("You lose!")
    elif (computer == 0 and user == 1):
        print("You lose!")
    elif (computer == 1 and user == 0):
        print("You win!")
    elif (computer == 0 and user == -1):
        print("You lose!")
    else:
        print("Something went wrong!")