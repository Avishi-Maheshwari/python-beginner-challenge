
# STUDENT MANAGEMENT SYSTEM

# Function to load student records from file
def load_students():
    students = []

    try:
        with open("students.txt", "r") as file:
            for line in file:
                try:
                    name, roll, marks = line.strip().split(",")
                    student = {
                        "name": name,
                        "roll": roll,
                        "marks": float(marks)
                    }
                    students.append(student)
                except ValueError:
                    continue

    except FileNotFoundError:
        pass

    return students


# Function to add a student
def add_student(students):
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    for student in students:
        if student["roll"] == roll:
            print("Roll number already exists!")
            return

    try:
        marks = float(input("Enter marks (0-100): "))

        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100.")
            return

    except ValueError:
        print("Invalid marks! Please enter a number.")
        return

    student = {
        "name": name,
        "roll": roll,
        "marks": marks
    }

    students.append(student)

    with open("students.txt", "a") as file:
        file.write(name + "," + roll + "," + str(marks) + "\n")

    print("Student added successfully!")


# Function to view all students
def view_students(students):
    if len(students) == 0:
        print("No student records found.")
    else:
        print("\n----- Student Records -----")

        for student in students:
            print("Name:", student["name"])
            print("Roll Number:", student["roll"])
            print("Marks:", student["marks"])
            print("--------------------------")


# Function to search student
def search_student(students):
    search_roll = input("Enter roll number to search: ")

    for student in students:
        if student["roll"] == search_roll:
            print("Student Found!")
            print("Name:", student["name"])
            print("Roll Number:", student["roll"])
            print("Marks:", student["marks"])
            return

    print("Student not found.")


# Function to calculate average marks
def calculate_average(students):
    if len(students) == 0:
        print("No student records found.")
    else:
        total = 0

        for student in students:
            total = total + student["marks"]

        average = total / len(students)

        print("Average Marks:", average)


# MAIN PROGRAM

students = load_students()

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student by Roll Number")
    print("4. Calculate Average Marks")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        add_student(students)

    elif choice == "2":
        view_students(students)

    elif choice == "3":
        search_student(students)

    elif choice == "4":
        calculate_average(students)

    elif choice == "5":
        print("Exiting program. Thank you!")
        break

    else:
        print("Invalid choice! Please enter 1 to 5.")
