import random
#list
choices=["rock", "paper", "scisors"]

#input ask player to enter his choice
layton=input("choose rock, paper or scissors : ").lower()

#computer choosing for its choice from the list
computer = random.choice(choices)

#printing the choice wich computer has choosen
print("computer choose",computer)

#if player has choosen what computer chose its a draw
if layton == computer:
    print("its a draw!")

#if player has rock and computer has scisors i wins
elif layton == "rock" and computer == "scisors":
    print("you wins")

# if player has paper and computer has rock i wins
elif layton == "paper" and computer == "rock":
    print("you wins")

#if player has scisors and computer has paper i wins
elif layton == "scisors" and computer == "paper":
    print ("you wins")

#if player failed in each of above the computer
else:
    print("computer wins!")
