import random as random
number = random.randint(1, 100)
print("Welcome to Number guessing Game:\n Guess the number between 1 upto 100: ")
while True:
    try:
        user=int(input("Enter the number: "))
        if user<number:
            print("Too low")
        elif user>number:
            print("Too high")
        else:
            print("You get the number")
            choice=input("Do you want to play the game again,y/n: ").lower()
            if choice.lower()== "y":
                number = random.randint(1, 100)
            else:
                break      
    except ValueError:
        print("Please enter a valid integer.")

