# Step 1: Get user input
n = int(input("Enter a number: "))  # Convert input to an integer

# Step 2: Initialize the Fibonacci sequence
a, b = 0, 1  # First two numbers
print("Fibonacci Sequence:", end=" ")

# Step 3: Generate the Fibonacci series
while a <= n:
    print(a, end=" ")  # Print the number
    a, b = b, a + b  # Update values

print()  # New line after sequence
