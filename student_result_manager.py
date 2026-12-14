student = {}

while True:
    print("\n------ STUDENT MANAGER APP ------")
    print("1. Add Student")
    print("2. View Student")
    print("3. Check Result")
    print("4. Exit")
    choice = input("Enter your choice (1-4): ")

    # add student
    if choice == "1":
        name = input("Enter student name: ")
        try:
            marks = int(input("Enter student marks: "))
        except ValueError:
            print("Invalid marks. Please enter a number.")
            continue
        student[name] = marks
        print(f"{name} added successfully with marks {marks}")

    # view student
    elif choice == "2":
        if not student:
            print("No student records found.")
        else:
            # .items() gives (key, value) pairs -> name, marks
            for name, marks in student.items():
                print(f"Student Name: {name}, Marks: {marks}")

    # check result
    elif choice == "3":
        name = input("Enter student name to check result: ")
        if name in student:
            marks = student[name]
            if marks >= 40:
                print(f"{name} has passed with marks {marks}.")
            else:
                print(f"{name} has failed with marks {marks}.")
        else:
            print(f"No record found for student {name}.")

    # exit
    elif choice == "4":
        print("Exiting the Student Manager App. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 4.")
