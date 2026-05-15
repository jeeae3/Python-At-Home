import random

print("Enter\n1 : rock\n2 : paper\n3 : scissor")

dict = {1: "Rock", 2 : "Paper", 3: "Scissor"}

player1 = int(input("Rock, Paper, Scissor, Shoot!...Enter your move: "))

player2 = random.randint(1,3)


print(f"You: {dict.get(player1)}!")
print(f"Other: {dict.get(player2)}!")


if (player1 == 1 and player2 == 2) or \
   (player1 == 2 and player2 == 3) or \
   (player1 == 3 and player2 == 1): 
    print ("You lost this round!")

elif player1 == player2:
    print("This round was tie!")

else: print ("You won this round!")


    