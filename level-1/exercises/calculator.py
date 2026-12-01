# Step 1: Get user input
num1 = int(input("Enter first number: "))  # Only whole numbers
operator = input("Enter operator (+, -, *, /): ")
num2 = int(input("Enter second number: "))  # Only whole numbers

# Step 2: Perform calculation
if operator == '+':
    result = num1 + num2
elif operator == '-':
    result = num1 - num2
elif operator == '*':
    result = num1 * num2
elif operator == '/':
    if num2 == 0:
        result = "Error! Cannot divide by zero."
    else:
        result = num1 / num2
else:
    result = "Invalid operator!"

# Step 3: Display result
print("Result:", result)
