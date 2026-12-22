```python
print(r'''
       .-=========-.
       |  HAUNTED  |
       |  MANSION  |
       |     ?     |
       '-----------'
''')

print("WELCOME TO THE HAUNTED MANSION!")
print("Your mission is to escape alive.")

choice1 = input(
    'You stand in front of the mansion. '
    'Do you enter or run away? (enter/run)\n'
).lower()

if choice1 == "enter":

    print("\nYou enter the mansion. The door closes behind you!")

    choice2 = input(
        'There are two hallways. Do you go left or right?\n'
    ).lower()

    if choice2 == "left":

        choice3 = input(
            'You find a locked room. '
            'Do you search for a key or break the door? '
            '(search/break)\n'
        ).lower()

        if choice3 == "search":
            print("\nYou find a golden key!")

            choice4 = input(
                'You hear footsteps. Do you hide or run? (hide/run)\n'
            ).lower()

            if choice4 == "hide":
                print("The footsteps pass. You escape through a secret exit!")
                print("YOU WIN!")

            elif choice4 == "run":
                print("The ghost catches you. GAME OVER!")

            else:
                print("Invalid choice. GAME OVER!")

        elif choice3 == "break":
            print("The noise attracts a ghost. GAME OVER!")

        else:
            print("Invalid choice. GAME OVER!")

    elif choice2 == "right":

        choice3 = input(
            'You find a staircase. Do you go upstairs or downstairs? '
            '(up/down)\n'
        ).lower()

        if choice3 == "up":
            print("You find a window and escape. YOU WIN!")

        elif choice3 == "down":
            print("You enter the basement. The door locks behind you. GAME OVER!")

        else:
            print("Invalid choice. GAME OVER!")

    else:
        print("You stand still until the ghost finds you. GAME OVER!")

elif choice1 == "run":
    print("You run away safely. But you never discover the mansion's secret.")

else:
    print("Invalid choice. GAME OVER!")
```
