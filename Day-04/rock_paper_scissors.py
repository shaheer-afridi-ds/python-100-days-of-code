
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

game_images = [rock, paper, scissors]

print("Welcome to Rock, Paper, Scissors!")

try:
    user_choice = int(input(
        "What do you choose? Type 0 for Rock, "
        "1 for Paper or 2 for Scissors.\n"
    ))

    if user_choice < 0 or user_choice > 2:
        print("You typed an invalid number. You lose!")

    else:
        print("Your choice:")
        print(game_images[user_choice])

        computer_choice = random.randint(0, 2)

        print("Computer chose:")
        print(game_images[computer_choice])

        if user_choice == computer_choice:
            print("It's a draw!")

        elif (
            (user_choice == 0 and computer_choice == 2)
            or (user_choice == 1 and computer_choice == 0)
            or (user_choice == 2 and computer_choice == 1)
        ):
            print("You win!")

        else:
            print("You lose!")

except ValueError:
    print("Invalid input! Please enter 0, 1, or 2.")
