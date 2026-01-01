import random

secret_number = random.randint(1,20)
print("Welcome To The Guessing Game")
print("Print a Number Between 1 to 20")

guess = None

for i in range(5):
    guess = int(input("Enter Your Guess :  "))
    
    if guess == secret_number:
        print("CoNgRaTuLaTiOn YoU WON the GaMe")
        exit()
    
    elif guess > secret_number:
        print("Your guessing number is Bigger")
    
    elif guess < secret_number:
        print("Your guessing number is Smaller")

print("You Lose. Better luck next time")