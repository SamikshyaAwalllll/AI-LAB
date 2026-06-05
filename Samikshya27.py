import random

# Function for the guessing game
def guessing_game():
    number = random.randint(1, 10)
    attempts = 0

    while True:
        guess = int(input("Guess a number (1 to 10): "))
        attempts += 1

        if guess == number:
            print("Correct! You guessed it in", attempts, "tries.")
            break
        elif guess < number:
            print("Too low!")
        else:
            print("Too high!")

# Run game
guessing_game()