def count_words_and_characters(file_name):
    # Step 1: Open and read the file
    try:
        with open(file_name, 'r') as file:
            content = file.read()

            # Step 2: Count words and characters
            words = content.split()
            num_words = len(words)
            num_characters = len(content)

            # Step 3: Save the result to a new file
            result_file = 'count_result.txt'
            with open(result_file, 'w') as result:
                result.write(f"Word Count: {num_words}\n")
                result.write(f"Character Count: {num_characters}\n")

            print(f"Word count and character count have been saved to {result_file}.")

    except FileNotFoundError:
        print(f"The file '{file_name}' does not exist.")


# Ask the user for the filename
file_name = input("Enter the name of the text file to read: ")
count_words_and_characters(file_name)
