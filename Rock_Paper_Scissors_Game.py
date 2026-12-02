# Rock & Paper & Scissor
import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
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
game_image=[rock,paper,scissors]

Human_choice = int(input("Enter your choice 0-Rock, 1-Paper, 2-Scissors\n"))
if Human_choice >=0 and Human_choice <= 2:
    print(game_image[Human_choice])

computer_choice = random.randint(0,2)
print("Computer chose: ")
print(game_image[computer_choice])

if Human_choice >=3 or Human_choice < 0:
    print("Yoy Enter a invalid Number. You Lose!")
elif Human_choice == 0 and computer_choice == 2:
    print(f"You wins!")
elif computer_choice == 0 and Human_choice == 2:
    print(f"You lose!")
elif computer_choice > Human_choice:
    print(f"You lose!")
elif Human_choice > computer_choice :
    print(f"You win!")
elif computer_choice == Human_choice:
    print("It's a draw!")
