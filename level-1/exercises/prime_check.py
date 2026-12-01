import math  # To use square root function

# Step 1: Define function to check if number is prime
def is_prime(number):
    if number <= 1:
        return False  # Numbers less than or equal to 1 are not prime
    for i in range(2, int(math.sqrt(number)) + 1):
        if number % i == 0:  # If number is divisible by any number other than 1 and itself
            return False  # Not a prime number
    return True  # If no divisors found, it's prime

# Step 2: Get user input
num = int(input("Enter a number to check if it's prime: "))

# Step 3: Check and display result
if is_prime(num):
    print(f"{num} is a prime number.")
else:
    print(f"{num} is not a prime number.")
