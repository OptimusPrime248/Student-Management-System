students = []

subjects = [
    "Science",
    "SST",
    "Maths",
    "English",
    "Hindi",
    "Computer",
    "Art"
]

# Add Student
def add_student():

    name = input("Enter Student Name: ")
    roll = input("Enter Roll Number: ")
    student_class = input("Enter Class: ")
    mobile = input("Enter Mobile Number: ")

    marks = {}

    print("\nEnter Subject Marks")

    for subject in subjects:
        mark = int(input(subject + " Marks: "))
        marks[subject] = mark

    total = sum(marks.values())
    percentage = total / len(subjects)

    student = {
        "Name": name,
        "Roll": roll,
        "Class": student_class,
        "Mobile": mobile,
        "Marks": marks,
        "Total": total,
        "Percentage": percentage
    }

    students.append(student)

    print("\nStudent Added Successfully!")

# Show Students
def show_students():

    for student in students:

        print("\n------------------------")
        print("Student Name:", student["Name"])
        print("Roll Number:", student["Roll"])
        print("Class:", student["Class"])
        print("Mobile:", student["Mobile"])

        print("\nSubject Marks:")

        for subject, mark in student["Marks"].items():
            print(subject, ":", mark)

        print("\nTotal Marks:", student["Total"], "/ 700")
        print("Percentage:", student["Percentage"], "%")

        print("------------------------")

# Search Student
def search_student():

    roll = input("Enter Roll Number: ")

    for student in students:

        if student["Roll"] == roll:

            print("\nStudent Found!")
            print("Name:", student["Name"])
            print("Roll:", student["Roll"])
            print("Class:", student["Class"])
            print("Mobile:", student["Mobile"])

            print("\nSubject Marks:")

            for subject, mark in student["Marks"].items():
                print(subject, ":", mark)

            print("\nTotal:", student["Total"], "/ 700")
            print("Percentage:", student["Percentage"], "%")

            return

    print("Student Not Found!")

# Main Menu
while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Show All Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter Your Choice, option number : ")

    if choice == "1":
        add_student()

    elif choice == "2":
        show_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
