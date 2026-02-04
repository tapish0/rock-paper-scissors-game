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
game_image = [rock, paper, scissors]
choice = int(input("what do you choose? Type '0' for rock, '1' for paper and 2 for 'scissors'" ))
computer_choice = random.randint(0,2)
if choice == 0:
    print(game_image[choice])
    if choice == 0 and computer_choice == 1:
        print("computer chose",game_image[computer_choice])
        print("you lose!")
    elif choice == 0 and computer_choice == 2:
        print("computer chose",game_image[computer_choice])
        print("you win!")
    else:
        print("computer chose",game_image[computer_choice])
        print("its a draw!")

elif choice == 1:
    print(paper)
    if choice == 1 and computer_choice == 0:
        print("computer chose",game_image[computer_choice])
        print("you win!")
    elif choice == 1 and computer_choice == 2:
        print("computer chose",game_image[computer_choice])
        print("you lose!")
    else:
        print("computer chose",game_image[computer_choice])
        print("its a draw!")

elif choice == 2:
    print(scissors)
    if choice == 2 and computer_choice == 0:
        print("computer chose",game_image[computer_choice])
        print("you lose!")
    elif choice == 2 and computer_choice == 1:
        print("computer chose ",game_image[computer_choice])
        print("you win!")
    else:
        print("computer chose ",game_image[computer_choice])
        print("its a draw!")
else:
    print(" Please enter a vaild input!")

