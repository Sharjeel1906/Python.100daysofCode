from random import random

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
img = [rock,paper,scissors]
player_choice = int(input("what you want to choose.for rock entre 0,for paper entre 1 or for scissors entre 2 ="))
print(img[player_choice])
import random
computer_choice = random.randint(0,2)
print("Computer choose")
print(img[computer_choice])
if computer_choice == 0 and player_choice == 1:
    print("You Won")
elif player_choice == 2 and computer_choice == 1:
    print("You Won")
elif player_choice == 0 and computer_choice == 1:
    print("You Won")
else:
    print("You Lost")