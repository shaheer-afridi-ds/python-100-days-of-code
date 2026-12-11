
# ==========================================
# DAY 02 - PYTHON DATA TYPES AND OPERATORS
# ==========================================


# 1. DATA TYPES

# String
print("Hello"[0])  # Subscripting
print("123" + "345")

# Integer
print(123 + 345)
print(123_456_789)

# Float
print(3.14159)

# Boolean
print(True)
print(False)


# 2. TYPE ERRORS

# len(12345) causes a TypeError.
# len() works with strings.

print(len("Hello"))


# 3. TYPE CHECKING

print(type("abc"))
print(type(123))
print(type(3.14))
print(type(True))


# 4. TYPE CONVERSION

name_of_the_user = input("Enter your name: ")
length_of_name = len(name_of_the_user)

print(type("Number of letters in your name: "))
print(type(length_of_name))

print("Number of letters in your name: " + str(length_of_name))


# 5. BASIC OPERATORS

print("My age: " + str(12))

print(123 + 456)  # Addition
print(7 - 3)      # Subtraction
print(3 * 2)      # Multiplication
print(5 / 3)      # Division
print(5 // 3)     # Floor division
print(2 ** 3)     # Exponentiation


# 6. PEMDAS

# Parentheses
# Exponents
# Multiplication / Division
# Addition / Subtraction

print(3 * 3 + 3 / 3 - 3)  # Output: 7.0
print(3 * (3 + 3) / 3 - 3)  # Output: 3.0


# 7. FLOORING AND ROUNDING

print(int(3.738492))
print(round(3.738492))
print(round(3.14159))
print(round(3.14159, 2))


# 8. ASSIGNMENT OPERATORS

score = 0

score += 1
print(score)

score -= 1
score *= 2
score /= 2


# 9. F-STRINGS

age = 12

print(f"I am {age} years old.")

score = 0
height = 1.8
is_winning = True

print(
    f"Your score is = {score}, "
    f"your height is {height}. "
    f"You are winning is {is_winning}"
)


# ==========================================
# END OF DAY 02 PRACTICE
# ==========================================
