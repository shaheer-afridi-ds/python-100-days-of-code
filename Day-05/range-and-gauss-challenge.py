# Using range()

print(range(1, 10))

for number in range(1, 10):
    print(number)

for number in range(1, 11):
    print(number)


# Gauss Challenge: Sum of numbers from 1 to 100

total = 0

for number in range(1, 101):
    total += number

print("Total:", total)
