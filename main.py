import random
print("🎮 Rock Paper Scissor Game ")

choices=["Rock","Paper","Scissor"]

while True:
        user = input("Enter your choice (Rock/Paper/Scissors): ")

        computer = random.choice(choices)

        print("\nYou chose:", user)
        print("Computer chose:", computer)

        if user == computer:
            print("🤝 Draw!")

        elif user == "Rock" and computer == "Scissors":
            print("🎉 You Win!")

        elif user == "Scissors" and computer == "Paper":
            print("🎉 You Win!")

        elif user == "Paper" and computer == "Rock":
            print("🎉 You Win!")

        else:
            print("😢 Computer Wins!")
        
        again = input("Play again? (yes/no): ")
        if again.lower() != "yes":
            print("Game Over")
            break    
        