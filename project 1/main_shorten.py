import random

# Computer randomly chooses 0, 1, or 2
computer = random.choice([0, 1, 2])

# Dictionary mapping user input to numbers
youDict = {"r": 0, "p": 1, "s": 2}
reverseDict = {0: "rock", 1: "paper", 2: "scissors"}  # Fixed "sisser" typo

# Taking user input and validating it
youstr = input("Enter your choice (r for rock, p for paper, s for scissors): ").lower()

if youstr not in youDict:
    print("Invalid input! Please enter 'r', 'p', or 's'.")
    exit()

you = youDict[youstr]  # Convert user input to number

# Display choices
print(f"You chose {reverseDict[you]}")
print(f"Computer chose {reverseDict[computer]}")

# Determine the winner
if computer == you:
    print("It's a draw!")
elif (you == 0 and computer == 2) or (you == 1 and computer == 0) or (you == 2 and computer == 1):
    print("You win!")
else:
    print("You lose!")
