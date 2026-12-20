
import csv

try:
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))

    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100")

    with open("marks.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, marks])

    print("Record saved successfully!")

except ValueError as e:
    print("Error:", e)

except FileNotFoundError:
    print("CSV file not found!")

print("\nStudent Records:")

try:
    with open("marks.csv", "r") as file:
        reader = csv.reader(file)

        for row in reader:
            print(row)

except FileNotFoundError:
    print("No records found!")
