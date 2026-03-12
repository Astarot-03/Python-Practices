import random

print("===================")
print("Rock Paper Scissors")
print("===================")

print("1) ✊")
print("2) ✋")
print("3) ✌️")
print("4) 🦎")
print("5) 🖖")

player = int(input("Pick a number: "))
computer = random.randint(1, 5)

if player not in (1, 2, 3, 4, 5):
    print("Wrong number, try again!")
else:
    choices = {1: "✊", 2: "✋", 3: "✌️", 4: "🦎", 5: "🖖"}
    print("You chose:", choices[player])
    print("CPU chose:", choices[computer])

    if player == computer:
        print("It's a tie!")
    elif (player == 1 and computer == 3) or \
         (player == 2 and computer == 1) or \
         (player == 3 and computer == 2) or \
         (player == 1 and computer == 4) or \
         (player == 4 and computer == 5) or \
         (player == 5 and computer == 3) or \
         (player == 3 and computer == 4) or \
         (player == 4 and computer == 2) or \
         (player == 2 and computer == 5) or \
         (player == 5 and computer == 1):
        print("The player won!")
    else:
        print("CPU won!")