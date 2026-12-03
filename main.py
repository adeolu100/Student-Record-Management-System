import json


def load_students():
    try:
        with open("students.json", "r") as file:
            students = json.load(file)
            return students
    except FileNotFoundError:
        return {}

def save_students(students):
    with open("students.json", "w") as file:
        json.dump(students, file, indent = 4)

def get_valid_age():
    while True:
        try:
            age = int(input("Enter Student Age: "))

            if age <= 0:
                print("Age must be greater than zero!")
                continue

            return age

        except ValueError:
            print("Invalid age! Please enter a number.")

def get_valid_text(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("This field cannot be empty. Please try again.")


def add_student(students):
    student_id = input("Enter Student Id: ").upper()
    if student_id in students:
        print("Student ID already exists!")
        return
    name = get_valid_text("Enter student name: ")
    age = get_valid_age()
    course = get_valid_text("Enter the student course: ")
    students[student_id] = {
        "name": name,
        "age": age,
        "course": course
    }
    save_students(students)
    print("Student added successfully")
    
def view_students(students):
    if not students:
        print("No Student records found")
        return
    print("\n===== STUDENT RECORDS =====")
    for student_id, details in students.items():
        print(f"\nStudent ID: {student_id}")
        print(f"Student name: {details['name']}")
        print(f"Student age: {details['age']}")
        print(f"Student course: {details['course']}")
        print("-"*30)

def search_student(students):
    student_id = input("Enter Student ID to search: ").upper()
    if student_id in students:
        details = students[student_id]

        print("\n===== STUDENT FOUND =====")
        print(f"Student ID: {student_id}")
        print(f"Name: {details['name']}")
        print(f"Age: {details['age']}")
        print(f"Course: {details['course']}")

    else:
        print("Student not found!")

def update_student(students):
    student_id = input("Enter Student ID to update: ").upper()
    if student_id not in students:
        print("Student not found!")
        return

    print("\nEnter the new student information.")

    name = get_valid_text("Enter new name: ")
    age = get_valid_age()
    course = get_valid_text("Enter new course: ")

    students[student_id] = {
        "name": name,
        "age": age,
        "course": course
    }

    save_students(students)

    print("Student record updated successfully!")

def delete_student(students):
    student_id = input("Enter Student ID to delete: ").upper()
    if student_id not in students:
        print("Student not found!")
        return

    deleted_student = students.pop(student_id)

    save_students(students)

    print(f"{deleted_student['name']} has been deleted successfully!")


def main():
    while True:
        students = load_students()

        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")
        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            print("Thank you for using the Student Management System!")
            break
        else:
            print("Invalid choice! Please select between 1 and 6.")

main()