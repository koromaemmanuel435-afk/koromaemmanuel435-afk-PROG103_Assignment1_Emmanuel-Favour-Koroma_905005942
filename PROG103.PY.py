# Student Record Management Terminal System (No try-except)

students = []

# Function to validate number input
def get_valid_score():
    while True:
        score_input = input("Enter student score: ")

        # Allow integers and decimals
        if score_input.replace('.', '', 1).isdigit():
            score = float(score_input)

            if 0 <= score <= 100:
                return score
            else:
                print("Score must be between 0 and 100.")
        else:
            print("Invalid input! Please enter a number.")

# Function to calculate grade
def calculate_grade(score):
    if score >= 70:
        return "A"
    elif score >= 60:
        return "B"
    elif score >= 50:
        return "C"
    elif score >= 45:
        return "D"
    else:
        return "F"

# Function to add student
def add_student():
    name = input("Enter student name: ")
    student_id = input("Enter student ID: ")

    score = get_valid_score()
    grade = calculate_grade(score)

    student = {
        "name": name,
        "id": student_id,
        "score": score,
        "grade": grade
    }

    students.append(student)
    print("✅ Student added successfully!")

# Function to display students
def display_students():
    if not students:
        print("No student records found.")
        return

    print("\n--- Student Records ---")
    for s in students:
        print(f"Name: {s['name']}, ID: {s['id']}, Score: {s['score']}, Grade: {s['grade']}")

# Function to search student
def search_student():
    search_id = input("Enter student ID to search: ")

    found = False
    for s in students:
        if s["id"] == search_id:
            print(f"Name: {s['name']}, ID: {s['id']}, Score: {s['score']}, Grade: {s['grade']}")
            found = True
            break

    if not found:
        print("❌ Student not found.")

# Main program loop
while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        print("Exiting program...")
        break
    else:
        print("Invalid choice! Please select 1–4.")