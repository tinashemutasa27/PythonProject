# Student Score Tracker Application

# List to store students (each student is a dictionary)
students = []

# Function to add a student
def add_student():
    name = input("Enter student name: ")
    scores = []

    num = int(input("How many scores? "))

    for i in range(num):
        score = float(input(f"Enter score {i+1}: "))
        scores.append(score)

    student = {
        "name": name,
        "scores": scores
    }

    students.append(student)
    print("Student added successfully!\n")


# Function to calculate average
def calculate_average(scores):
    return sum(scores) / len(scores)


# Function to display all students
def display_students():
    if not students:
        print("No students found.\n")
        return

    for student in students:
        avg = calculate_average(student["scores"])
        print(f"Name: {student['name']}")
        print(f"Scores: {student['scores']}")
        print(f"Average: {avg:.2f}") 
        print("-----------------------")


# Function to search student
def search_student():
    search_name = input("Enter student name to search: ")

    for student in students:
        if student["name"].lower() == search_name.lower():
            avg = calculate_average(student["scores"])
            print(f"\nFound: {student['name']}")
            print(f"Scores: {student['scores']}")
            print(f"Average: {avg:.2f}\n")
            return

    print("Student not found.\n")


# Main menu
while True:
    print("==== Student Score Tracker ====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.\n")  