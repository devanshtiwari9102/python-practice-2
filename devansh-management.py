students = []

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    marks = []

    for i in range(1, 4):
        mark = float(input(f"Enter subject {i} marks: "))
        marks.append(mark)

    total = sum(marks)
    average = total / 3

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 40:
        grade = "D"
    else:
        grade = "Fail"

    student = {
        "name": name,
        "roll": roll,
        "total": total,
        "average": average,
        "grade": grade
    }

    students.append(student)

    print("\nStudent added successfully!")

def display_students():
    if not students:
        print("No student records found.")
        return

    for student in students:
        print("\n--------------------")
        print("Name:", student["name"])
        print("Roll:", student["roll"])
        print("Total:", student["total"])
        print("Average:", student["average"])
        print("Grade:", student["grade"])

while True:
    print("\n===== STUDENT MANAGEMENT =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")