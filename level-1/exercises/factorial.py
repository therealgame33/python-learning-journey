# Step 1: Get user input
n = int(input("Enter a number: "))

# Step 2: Initialize factorial result
factorial = 1

# Step 3: Compute factorial using a loop
for i in range(1, n + 1):
    factorial *= i  # Multiply each number

# Step 4: Display the result
print("Factorial of", n, "is", factorial)
