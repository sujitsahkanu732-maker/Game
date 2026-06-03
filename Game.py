import random

Choices =["rock","paper","scissors"]

print("=== Rock Paper Scissors Game ===")

while True:
    user = input("Enter rock, paper, or scissors: ").lower()

    if user not in Choices:
        print("Invalid choice! Try again.")
        continue
    computer = random.choice(Choices)

    print("you chose:", user)
    print("computer chose:", computer)


    if user == computer:
        print("It's a tie!")

    elif(
    (user == "rock" and computer == "scissors") or 
    (user == "paper" and computer == "rock") or 
    (user == "scissors" and computer == "paper")
    ):
        print("You win!")
    else:
        print("Computer wins!")

    play_again = input("Play again? (yes/no): ").lower()
    if play_again != "yes":
        print("Thanks for playing!")
        break