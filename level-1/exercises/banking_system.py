# Step 1: Initialize balance
balance = 0

# Step 2: Define the banking functions
def deposit(amount):
    global balance
    balance += amount
    print(f"Deposited: ${amount}. Your new balance is ${balance}.")

def withdraw(amount):
    global balance
    if amount > balance:
        print("Insufficient funds!")
    else:
        balance -= amount
        print(f"Withdrew: ${amount}. Your new balance is ${balance}.")

def check_balance():
    print(f"Your current balance is ${balance}.")

# Step 3: Main banking system
def banking_system():
    while True:
        print("\n--- Simple Banking System ---")
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. Exit")

        # Get user choice
        choice = input("Choose an option (1/2/3/4): ")

        if choice == '1':
            amount = float(input("Enter amount to deposit: $"))
            deposit(amount)
        elif choice == '2':
            amount = float(input("Enter amount to withdraw: $"))
            withdraw(amount)
        elif choice == '3':
            check_balance()
        elif choice == '4':
            print("Exiting the banking system. Goodbye!")
            break  # Exit the loop
        else:
            print("Invalid choice. Please choose a valid option (1-4).")

# Step 4: Run the banking system
banking_system()
