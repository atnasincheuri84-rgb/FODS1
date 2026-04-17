import random

def guessing_game():
    secret_number = random.randint(1, 50)
    attempts_allowed = 7

    print("Welcome to the Number Guessing Game!")
    print(f"I'm thinking of a number between 1 and 50. You have {attempts_allowed} attempts.")

    for attempt in range(1, attempts_allowed + 1):
        try:   
            guess = int(input(f"Attempt {attempt}: Enter your guess: "))
            
            if guess < 1 or guess > 50:
                print("Please guess a number within the 1-50 range.")
                continue

            if guess < secret_number:
                print("Too low!")
            elif guess > secret_number:
                print("Too high!")
            else:
                print(f"Correct! You guessed the number in {attempt} attempts.")
                return # Exit the function since they won

        except ValueError:
            print("Invalid input! Please enter a whole number.")

    print(f"\nGame Over. The number was {secret_number}.")
    print("Better luck next time!") 

guessing_game()
 