"""
WORKFLOW OF PROJECT:
1 - Input from user -> Rock, Paper, Scissor
2 - Computer randomly selects one option from Rock, Paper, Scissor
3 - Result print - Who wins

Cases:
A - Rock
Rock - Rock = Tie
Rock - Paper = Paper wins
Rock - Scissor = Rock wins

B - Paper
Paper - Rock = Paper wins
Paper - Paper = Tie
Paper - Scissor = Scissor wins

C - Scissor
Scissor - Rock = Rock wins
Scissor - Paper = Scissor wins
Scissor - Scissor = Tie
"""

import random
item_list = ["Rock", "Paper", "Scissor"]

user_choice = input("Enter your move = Rock, Paper, Scissor: ")
computer_choice = random.choice(item_list)

print(f"User choice: {user_choice} , Computer choice: {computer_choice}")

if user_choice == computer_choice:
    print("Both chooses same: Tie")
    
elif user_choice == "Rock":
    if computer_choice == "Paper":
        print("Paper Covers Rock = Computer wins")
    else:
        print("Rock Smashes Scissor = User wins")

elif user_choice == "Paper":
    if computer_choice == "Scissor":
        print("Scissor Cuts Paper = Computer wins")
    else:
        print("Paper Covers Rock = User wins")

elif user_choice == "Scissor":
    if computer_choice == "Paper":
        print("Scissor Cuts Paper = User wins")
    else:
        print("Rock Smashes Scissor = Computer wins")

else:
    print("Invalid input! Please choose Rock, Paper, or Scissor.")


