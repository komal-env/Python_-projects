
import csv
import json
import os

# Dataset file names
CSV_FILE = "students.csv"
JSON_FILE = "analysis.json"


# Create CSV file if it does not exist
def create_file():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Name", "Age", "Marks", "Course"])

        print("Dataset created successfully!")


# View all student records
def view_records():
    try:
        with open(CSV_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)
            records = list(reader)

            if not records:
                print("No records found.")
                return

            print("\n---------- STUDENT RECORDS ----------")

            for student in records:
                print(
                    f"ID: {student['ID']} | "
                    f"Name: {student['Name']} | "
                    f"Age: {student['Age']} | "
                    f"Marks: {student['Marks']} | "
                    f"Course: {student['Course']}"
                )

    except FileNotFoundError:
        print("Dataset file not found!")


# Add a new student
def add_record():
    try:
        student_id = input("Enter Student ID: ").strip()
        name = input("Enter Name: ").strip()
        age = int(input("Enter Age: "))
        marks = float(input("Enter Marks: "))
        course = input("Enter Course: ").strip()

        if not student_id or not name or not course:
            print("ID, name and course cannot be empty.")
            return

        if age <= 0 or not 0 <= marks <= 100:
            print("Invalid age or marks.")
            return

        # Check duplicate ID
        with open(CSV_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)

            for student in reader:
                if student["ID"] == student_id:
                    print("Student ID already exists!")
                    return

        with open(CSV_FILE, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([student_id, name, age, marks, course])

        print("Student added successfully!")

    except ValueError:
        print("Please enter valid numeric values for age and marks.")

    except FileNotFoundError:
        print("Dataset file not found!")


# Search student using ID
def search_record():
    search_id = input("Enter Student ID to search: ").strip()

    try:
        with open(CSV_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)

            for student in reader:
                if student["ID"] == search_id:
                    print("\nStudent Found!")
                    print(student)
                    return

            print("Student not found.")

    except FileNotFoundError:
        print("Dataset file not found!")


# Update student information
def update_record():
    update_id = input("Enter Student ID to update: ").strip()

    try:
        with open(CSV_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)
            records = list(reader)

        found = False

        for student in records:
            if student["ID"] == update_id:
                found = True

                print("Leave a field blank to keep its current value.")

                name = input(f"New Name ({student['Name']}): ").strip()
                age = input(f"New Age ({student['Age']}): ").strip()
                marks = input(f"New Marks ({student['Marks']}): ").strip()
                course = input(f"New Course ({student['Course']}): ").strip()

                if name:
                    student["Name"] = name

                if age:
                    new_age = int(age)
                    if new_age <= 0:
                        print("Age must be positive.")
                        return
                    student["Age"] = str(new_age)

                if marks:
                    new_marks = float(marks)
                    if not 0 <= new_marks <= 100:
                        print("Marks must be between 0 and 100.")
                        return
                    student["Marks"] = str(new_marks)

                if course:
                    student["Course"] = course

                break

        if not found:
            print("Student not found.")
            return

        with open(CSV_FILE, "w", newline="") as file:
            fieldnames = ["ID", "Name", "Age", "Marks", "Course"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(records)

        print("Student updated successfully!")

    except ValueError:
        print("Invalid age or marks. Please try again.")

    except FileNotFoundError:
        print("Dataset file not found!")


# Delete a student record
def delete_record():
    delete_id = input("Enter Student ID to delete: ").strip()

    try:
        with open(CSV_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)
            records = list(reader)

        updated_records = [
            student for student in records
            if student["ID"] != delete_id
        ]

        if len(updated_records) == len(records):
            print("Student not found.")
            return

        with open(CSV_FILE, "w", newline="") as file:
            fieldnames = ["ID", "Name", "Age", "Marks", "Course"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(updated_records)

        print("Student deleted successfully!")

    except FileNotFoundError:
        print("Dataset file not found!")


# Calculate dataset statistics
def calculate_statistics():
    try:
        with open(CSV_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)
            records = list(reader)

        if not records:
            print("No records available for analysis.")
            return None

        marks = [float(student["Marks"]) for student in records]

        analysis = {
            "total_students": len(records),
            "average_marks": round(sum(marks) / len(marks), 2),
            "highest_marks": max(marks),
            "lowest_marks": min(marks)
        }

        print("\n---------- DATASET ANALYSIS ----------")
        print("Total Students:", analysis["total_students"])
        print("Average Marks:", analysis["average_marks"])
        print("Highest Marks:", analysis["highest_marks"])
        print("Lowest Marks:", analysis["lowest_marks"])

        return analysis

    except FileNotFoundError:
        print("Dataset file not found!")
        return None

    except ValueError:
        print("Dataset contains invalid marks.")
        return None


# Export analysis into JSON
def export_analysis():
    analysis = calculate_statistics()

    if analysis is None:
        return

    try:
        with open(JSON_FILE, "w") as file:
            json.dump(analysis, file, indent=4)

        print("Analysis exported to JSON successfully!")

    except OSError as error:
        print("Error while saving JSON:", error)


# Display dataset information
def dataset_information():
    try:
        if os.path.exists(CSV_FILE):
            size = os.path.getsize(CSV_FILE)

            with open(CSV_FILE, "r", newline="") as file:
                reader = csv.DictReader(file)
                total_records = sum(1 for row in reader)

            print("\n---------- DATASET INFORMATION ----------")
            print("File Name:", CSV_FILE)
            print("Total Records:", total_records)
            print("File Size:", size, "bytes")
            print("Absolute Path:", os.path.abspath(CSV_FILE))
        else:
            print("Dataset does not exist.")

    except OSError as error:
        print("Error:", error)


# Main menu
def main():

    create_file()

    while True:

        print("\n========== DATASET MANAGER ==========")
        print("1. View All Records")
        print("2. Search a Record")
        print("3. Add New Record")
        print("4. Update a Record")
        print("5. Delete a Record")
        print("6. Calculate Statistics")
        print("7. Export Analysis to JSON")
        print("8. View Dataset Information")
        print("9. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            view_records()

        elif choice == "2":
            search_record()

        elif choice == "3":
            add_record()

        elif choice == "4":
            update_record()

        elif choice == "5":
            delete_record()

        elif choice == "6":
            calculate_statistics()

        elif choice == "7":
            export_analysis()

        elif choice == "8":
            dataset_information()

        elif choice == "9":
            print("Thank you for using Dataset Manager!")
            break

        else:
            print("Invalid choice! Please enter 1 to 9.")


# Program execution
if __name__ == "__main__":
    main()
