import random  # Step 1: Import random module

# Step 2: Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

print("Welcome to the Guess the Number Game!")
print("I have selected a number between 1 and 100. Try to guess it.")

# Step 3: Loop until the user guesses correctly
while True:
    guess = int(input("Enter your guess: "))  # Get user input

    if guess > secret_number:
        print("Too high! Try again.")  # Hint for high guess
    elif guess < secret_number:
        print("Too low! Try again.")  # Hint for low guess
    else:
        print("Congratulations! You guessed it!")  # Correct guess
        break  # Exit the loop
