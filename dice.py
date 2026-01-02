import random

dice_roll = int(input("How many dice rolls do you want? "))
count = 0

while dice_roll > 0:
    choice = input("Please roll the dice (y/n)? ").lower()

    if choice == "y":
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        count += 1
        dice_roll -= 1
        print(f"You rolled a {dice1} and a {dice2}")

    elif choice == "n":
        print("Thanks for playing!")
        break

    else:
        print("Invalid entry, please enter y or n.")

print(f"You rolled {count} times!")
