import random

def guessing_game():
    """A simple number guessing game."""
    
    # Generate a random number between 1 and 100
    answer = random.randint(1, 100)
    guess = 0
    guess_count = 0
    
    print("Guess the Number!")
    print("I'm thinking of a number between 1 and 100.")
    
    # Loop until the player guesses the correct number
    while guess != answer:
        try:
            # Get the player's guess
            guess = int(input("What is your guess? "))
            guess_count += 1 # Increment the guess counter
            
            # Compare the guess to the answer
            if guess < answer:
                print("Too low! Try again.")
            elif guess > answer:
                print("Too high! Try again.")
            else:
                print(f"Congratulations! You guessed the number in {guess_count} tries!")
                
        except ValueError:
            print("That's not a valid number. Please enter an integer.")

# Start the game
guessing_game()
