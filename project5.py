
while True:

    print("\n================================")
    print("     STUDENT MANAGEMENT SYSTEM")
    print("================================")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Exit")
    print("================================")

    choice = int(input("Enter your choice: "))

    match choice:

        case 1:
            print("\n--- ADD STUDENT ---")

            sid = input("Enter Student ID: ")
            name = input("Enter Student Name: ")
            age = input("Enter Age: ")
            course = input("Enter Course: ")
            marks = input("Enter Marks: ")

            with open("students.txt", "a", encoding="utf-8") as f:

                f.write(f"{sid},{name},{age},{course},{marks}\n")

            print("\nStudent details saved successfully!")

        case 2:
            print("\n--- ALL STUDENT RECORDS ---")

            try:
                with open("students.txt", "r", encoding="utf-8") as f:

                    records = f.readlines()

                    if len(records) == 0:
                        print("No student records found.")

                    else:
                        for record in records:
                            details = record.strip().split(",")

                            print("\nStudent ID:", details[0])
                            print("Name:", details[1])
                            print("Age:", details[2])
                            print("Course:", details[3])
                            print("Marks:", details[4])
                            print("------------------------")

            except FileNotFoundError:
                print("No student records found.")

        case 3:
            print("\n--- SEARCH STUDENT ---")

            search_id = input("Enter Student ID to search: ")

            found = False

            try:
                with open("students.txt", "r", encoding="utf-8") as f:

                    for record in f:
                        details = record.strip().split(",")

                        if details[0] == search_id:
                            print("\nStudent Found!")
                            print("Student ID:", details[0])
                            print("Name:", details[1])
                            print("Age:", details[2])
                            print("Course:", details[3])
                            print("Marks:", details[4])

                            found = True
                            break

                if not found:
                    print("Student not found!")

            except FileNotFoundError:
                print("No student records found.")

        case 4:
            print("\nThank you for using Student Management System!")
            break

        case _:
            print("\nInvalid choice! Please enter 1 to 4.")
