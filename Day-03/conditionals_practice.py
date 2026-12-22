# DAY 03 - CONTROL FLOW AND LOGICAL OPERATORS

# 1. Basic If / Else Statements

print("Welcome to the Rollercoaster!")

height = int(input("What is your height in cm? "))

if height >= 120:
    print("You can ride the rollercoaster!")
else:
    print("Sorry, you have to grow taller before you can ride.")


# 2. Checking Even or Odd Numbers

number_to_check = int(input("Enter a number to check: "))

if number_to_check % 2 == 0:
    print("Even")
else:
    print("Odd")


# 3. Nested If Statements

print("\nRollercoaster Age Check")

height = int(input("What is your height in cm? "))

if height >= 120:
    print("You can ride!")

    age = int(input("What is your age? "))

    if age < 12:
        print("Your ticket costs $5.")
    elif age <= 18:
        print("Your ticket costs $7.")
    else:
        print("Your ticket costs $12.")

else:
    print("Sorry, you cannot ride yet.")


# 4. Logical Operators

print("\nLogical Operators")

age = int(input("Enter your age: "))

if age >= 18 and age <= 30:
    print("You are between 18 and 30.")

if age < 18 or age > 60:
    print("You are outside the 18-60 age range.")

if not age < 18:
    print("You are 18 or older.")
