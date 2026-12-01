# Step 1: Get user input
text = input("Enter a word or sentence: ")

# Step 2: Preprocess the input (convert to lowercase & remove spaces)
cleaned_text = text.lower().replace(" ", "")

# Step 3: Check if it is a palindrome
if cleaned_text == cleaned_text[::-1]:  # Reverse and compare
    print("Yes, it's a palindrome!")
else:
    print("No, it's not a palindrome.")
