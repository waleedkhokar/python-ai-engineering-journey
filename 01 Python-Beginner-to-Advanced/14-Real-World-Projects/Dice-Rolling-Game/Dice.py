import random
while True:
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)

    print("First die:", dice1)
    print("Second die:", dice2)
    print("Total:", dice1 + dice2)
    choice = input("Would you like to roll again? (yes/no): ").lower()
    if choice != "yes":
        print("Thanks for playing!")
        break
