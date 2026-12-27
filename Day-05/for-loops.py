# Day 05 - For Loops and Iteration


# Example 1: Looping Through a List

fruits = ["Apple", "Peach", "Pear"]

for fruit in fruits:
    print(fruit)

print("Finished printing fruits!")


# Example 2: Repeating Instructions

for number in range(1, 6):
    print("Hello Python!")


# Example 3: Printing Numbers

for number in range(1, 11):
    print(number)


# Example 4: Fruit Pie Generator

fruits = ["Apple", "Peach", "Pear"]

for fruit in fruits:
    print(fruit + " pie")


# Example 5: Calculating Total

numbers = [10, 20, 30, 40, 50]

total = 0

for number in numbers:
    total += number

print("Total:", total)


# Example 6: Understanding Indentation

for number in range(1, 4):
    print("Inside the loop:", number)

print("Outside the loop: This runs only once.")
