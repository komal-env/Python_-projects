
import json


# ==========================================
# STUDENT CLASS
# ==========================================

class Student:

    college_name = "CV Raman Global University"

    def __init__(self, name, roll_no, branch, semester, marks):
        self.name = name
        self.roll_no = roll_no
        self.branch = branch
        self.semester = semester
        self.marks = marks

    def display_details(self):
        print("\n----------- Student Details -----------")
        print(f"Name       : {self.name}")
        print(f"Roll Number: {self.roll_no}")
        print(f"Branch     : {self.branch}")
        print(f"Semester   : {self.semester}")
        print(f"Marks      : {self.marks}")
        print(f"College    : {Student.college_name}")

    # Calculate total marks
    def calculate_total(self):
        return sum(self.marks)

    # Calculate percentage
    def calculate_percentage(self):
        if len(self.marks) == 0:
            return 0

        total = self.calculate_total()
        return total / (len(self.marks) * 100) * 100

    # Static method for grade calculation
    @staticmethod
    def calculate_grade(percentage):

        if percentage >= 90:
            return "A+"
        elif percentage >= 80:
            return "A"
        elif percentage >= 70:
            return "B"
        elif percentage >= 60:
            return "C"
        else:
            return "Fail"

    # Display complete result
    def display_result(self):
        percentage = self.calculate_percentage()
        grade = Student.calculate_grade(percentage)

        print("\n----------- Student Result -----------")
        print(f"Name       : {self.name}")
        print(f"Roll Number: {self.roll_no}")
        print(f"Total Marks: {self.calculate_total()}")
        print(f"Percentage : {percentage:.2f}%")
        print(f"Grade      : {grade}")

    # Class method to change college name
    @classmethod
    def change_college(cls, new_name):
        cls.college_name = new_name

    # Class method to count students
    @classmethod
    def get_total_students(cls, students):
        return len(students)

    # Static method to validate marks
    @staticmethod
    def validate_marks(marks):
        return (
            len(marks) > 0
            and all(0 <= mark <= 100 for mark in marks)
        )


# ==========================================
# STUDENT RECORDS
# ==========================================

students = []
FILE_NAME = "students.json"


# ==========================================
# INPUT VALIDATION
# ==========================================

def get_integer(message):

    while True:
        try:
            value = int(input(message))
            return value

        except ValueError:
            print("Please enter a valid number!")


def get_marks():

    while True:
        try:
            marks = list(
                map(
                    int,
                    input("Enter marks separated by spaces: ").split()
                )
            )

            if Student.validate_marks(marks):
                return marks

            print("Enter at least one mark between 0 and 100.")

        except ValueError:
            print("Please enter valid integer marks!")


# ==========================================
# FILE HANDLING
# ==========================================

def save_students():

    data = []

    for student in students:
        data.append({
            "name": student.name,
            "roll_no": student.roll_no,
            "branch": student.branch,
            "semester": student.semester,
            "marks": student.marks
        })

    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)


def load_students():

    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)

            for item in data:
                student = Student(
                    item["name"],
                    item["roll_no"],
                    item["branch"],
                    item["semester"],
                    item["marks"]
                )

                students.append(student)

        print("Student records loaded successfully!")

    except FileNotFoundError:
        print("No previous records found. Starting fresh.")

    except (json.JSONDecodeError, KeyError, TypeError, ValueError):
        print("Could not load records. Please check the data file.")


# ==========================================
# ADD STUDENT
# ==========================================

def add_student():

    print("\n----------- Add Student -----------")

    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    roll_no = get_integer("Enter roll number: ")

    # Check duplicate roll number
    for student in students:
        if student.roll_no == roll_no:
            print("This roll number already exists!")
            return

    branch = input("Enter branch: ").strip()

    if not branch:
        print("Branch cannot be empty!")
        return

    semester = get_integer("Enter semester: ")

    if semester <= 0:
        print("Semester must be positive!")
        return

    marks = get_marks()

    new_student = Student(
        name, roll_no, branch, semester, marks
    )

    students.append(new_student)

    save_students()

    print("Student added successfully!")


# ==========================================
# DISPLAY ALL STUDENTS
# ==========================================

def display_all_students():

    if not students:
        print("No student records available!")
        return

    print("\n========== ALL STUDENTS ==========")

    for student in students:
        student.display_details()


# ==========================================
# SEARCH STUDENT
# ==========================================

def search_student():

    search_roll_no = get_integer("Enter roll number to search: ")

    found = False

    for student in students:

        if student.roll_no == search_roll_no:
            student.display_details()
            found = True
            break

    if not found:
        print("Student not found!")


# ==========================================
# UPDATE STUDENT
# ==========================================

def update_student():

    search_roll_no = get_integer("Enter roll number to update: ")

    found = False

    for student in students:

        if student.roll_no == search_roll_no:

            print("\nEnter updated student details:")

            name = input("Enter new name: ").strip()
            branch = input("Enter new branch: ").strip()
            semester = get_integer("Enter new semester: ")
            marks = get_marks()

            if not name or not branch or semester <= 0:
                print("Invalid details. Update cancelled!")
                return

            student.name = name
            student.branch = branch
            student.semester = semester
            student.marks = marks

            save_students()

            print("Student details updated successfully!")

            student.display_details()

            found = True
            break

    if not found:
        print("Student not found!")


# ==========================================
# DELETE STUDENT
# ==========================================

def delete_student():

    search_roll_no = get_integer("Enter roll number to delete: ")

    for student in students:

        if student.roll_no == search_roll_no:

            students.remove(student)

            save_students()

            print("Student deleted successfully!")
            return

    print("Student not found!")


# ==========================================
# DISPLAY STUDENT RESULT
# ==========================================

def student_result():

    search_roll_no = get_integer("Enter roll number: ")

    for student in students:

        if student.roll_no == search_roll_no:
            student.display_result()
            return

    print("Student not found!")


# ==========================================
# CHANGE COLLEGE NAME
# ==========================================

def change_college_name():

    new_name = input("Enter new college name: ").strip()

    if new_name:
        Student.change_college(new_name)
        print("College name updated successfully!")
    else:
        print("College name cannot be empty!")


# ==========================================
# MAIN MENU
# ==========================================

def main():

    load_students()

    while True:

        print("\n========== STUDENT ACADEMIC MANAGEMENT SYSTEM ==========")

        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Calculate Student Result")
        print("6. Delete Student")
        print("7. Total Students")
        print("8. Change College Name")
        print("9. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            display_all_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            student_result()

        elif choice == "6":
            delete_student()

        elif choice == "7":
            total = Student.get_total_students(students)
            print(f"Total registered students: {total}")

        elif choice == "8":
            change_college_name()

        elif choice == "9":
            print("Thank you for using Student Academic Management System!")
            break

        else:
            print("Invalid choice! Please select 1-9.")


# ==========================================
# PROGRAM EXECUTION
# ==========================================

if __name__ == "__main__":
    main()
