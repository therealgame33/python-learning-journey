# Step 1: Get marks for 5 subjects
subject1 = int(input("Enter marks for Subject 1: "))
subject2 = int(input("Enter marks for Subject 2: "))
subject3 = int(input("Enter marks for Subject 3: "))
subject4 = int(input("Enter marks for Subject 4: "))
subject5 = int(input("Enter marks for Subject 5: "))

# Step 2: Calculate total and average
total = subject1 + subject2 + subject3 + subject4 + subject5
average = total / 5

# Step 3: Determine grade
if average >= 90:
    grade = "A+"
elif average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "Fail"

# Step 4: Display results
print("\n--- Student Report ---")
print("Total Marks:", total)
print("Average Marks:", average)
print("Grade:", grade)
