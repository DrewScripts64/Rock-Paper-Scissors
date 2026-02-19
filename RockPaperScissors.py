import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''
paper= '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''
scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

game_images = [rock, paper, scissors]

player_1 = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors?"))
if player_1 >= 0 and player_1 <= 2:
    print(game_images[player_1])

player_2 = random.randint(0,2)
print(f"Computer chose:")
print(game_images[player_2])

if player_1 == 0 and player_2 == 2:
    print("Player 1 Wins!")
elif player_1 >= 3 or player_1 < 0:
    print("You types an invalid number. You lose!")
elif player_2 == 0 and player_1 == 2:
    print("Player 2 Wins!")
elif player_2 > player_1:
    print("Player 2 Wins!")
elif player_1 > player_2:
    print("Player 1 Wins!")
elif player_1 == player_2:
    print("It's a tie!")



