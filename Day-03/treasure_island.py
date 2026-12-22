```python
print(r'''
*******************************************************************************
          |                   |                  |                     |
__________|___________________|__________________.=""_;=.___ __________|_______
|                   |  ,-"\_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.__ ___________|___________________|
          |                `"=._o`"=._      _`"=.__                     |
__________|_____________________:=._o "=._."_.-="'"=.___ __________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_.-"  ,. .` ` `` ,  `"-._"-._   ". '___________|
          |           |o`"=._` , "` ; .". ,  "-._"-._; ;              |
__________|___________| ;`-.o`"=._; ." ` '`." ` . "-._ /___________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=._.--" _o.-; ;___________|
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/____
____/______/______/______/_____"=._o--._   ;o|o;     _.;o;____/______/____
/______/______/______/_____________"=._o._; | ;_.--"o.--"____/______/____
____/______/______/___________________"=.o|o_.--""___/______/____/____
/______/______/______/______/______/______/______/______/______/____/
*******************************************************************************
''')

print("Welcome to Treasure Island!")
print("Your mission is to find the treasure.")

choice1 = input(
    "You're at a crossroad. Where do you want to go? "
    'Type "left" or "right".\n'
).lower()

if choice1 == "left":

    choice2 = input(
        "You've come to a lake. "
        "There is an island in the middle of the lake. "
        'Type "wait" to wait for a boat. '
        'Type "swim" to swim across.\n'
    ).lower()

    if choice2 == "wait":

        choice3 = input(
            "You arrive at the island unharmed. "
            "There is a house with three doors: "
            "one red, one yellow, and one blue. "
            "Which colour do you choose?\n"
        ).lower()

        if choice3 == "red":
            print("It's a room full of fire. Game Over!")

        elif choice3 == "yellow":
            print("You found the treasure. You Win!")

        elif choice3 == "blue":
            print("You enter a room full of beasts. Game Over!")

        else:
            print("You chose a door that doesn't exist. Game Over!")

    else:
        print("You were attacked by an angry trout. Game Over!")

else:
    print("You fell into a hole. Game Over!")
```
