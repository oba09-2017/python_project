
# Modules: a reusable function that we can import into our code to use.
# Import the random module:
import random

secret_number = random.randint(1, 15)
print("Guess a number between 1 and 15")

while True:
    try:
        guess = int(input("Enter your guess: "))

        if guess > secret_number:
            print("You guessed higher, try again")
        elif guess < secret_number:
            print("You guessed lower, try again.")
        else:
            print("Congratulations! You guessed the correct number")
            break
    except Exception as e:
        print(f"An error occured: {e}")

