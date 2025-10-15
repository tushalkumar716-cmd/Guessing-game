

import random

# computer picks a random number between 1 and 10
number = random.randint(1, 10)

print("Welcome to the Guessing Game!")
print("I have chosen a number between 1 and 10.")
print("You have 3 attempts to guess it correctly.")

print("\n")

for attempt in range(1, 5):
    guess = int(input(f"Attempt {attempt}: Enter your guess: "))

    if guess == number:
        print("🎉 Congratulations! You guessed it right!")
        break
    elif guess < number:
        print("Too low! Try a higher number.")
    else:
        print("Too high! Try a lower number.")

    if attempt == 4:
        print(f" Sorry, you're out of attempts. The correct number was {number}.")