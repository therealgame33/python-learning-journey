from collections import Counter  # Step 1: Import Counter from collections

# Step 2: Get user input (paragraph)
paragraph = input("Enter a paragraph: ")

# Step 3: Preprocess the text (convert to lowercase & remove punctuation)
# Optional: Remove punctuation using a simple loop or regex
paragraph = paragraph.lower()

# Step 4: Split the paragraph into words
words = paragraph.split()

# Step 5: Count the frequency of each word
word_count = Counter(words)

# Step 6: Display word frequencies
print("\nWord Frequency Count:")
for word, count in word_count.items():
    print(f"'{word}': {count}")
