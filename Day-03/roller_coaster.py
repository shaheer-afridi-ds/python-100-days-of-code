print("Welcome to the Rollercoaster!")

height = int(input("What is your height in cm? "))

bill = 0

if height >= 120:
    print("You can ride the rollercoaster!")

    age = int(input("What is your age? "))

    if age < 12:
        bill = 5
        print("Child tickets cost $5.")

    elif age <= 18:
        bill = 7
        print("Youth tickets cost $7.")

    elif 45 <= age <= 55:
        print("Everything is going to be okay. Enjoy a free ride!")

    else:
        bill = 12
        print("Adult tickets cost $12.")

    wants_photo = input("Do you want a photo taken? Y or N: ").upper()

    if wants_photo == "Y":
        bill += 3

    print(f"Your final bill is ${bill}.")

else:
    print("Sorry, you have to grow taller before you can ride.")
