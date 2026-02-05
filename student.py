students = []  


def add_student():
    name = input("Enter student name: ")

    students.append(name)

    print(f"Student '{name}' added successfully!\n")


def show_students():
    if not students:
        print("No students found!\n")
    else:
        print("List of Students:")
        for i, student in enumerate(students, start=1):
            print(f"{i}. {student}")
        print()  


def search_student():
    search_name = input("Enter name to search: ")

    if search_name in students:
        print(f"Student '{search_name}' found!\n")
    else:
        print(f"Student '{search_name}' not found!\n")


while True:
    print("------ Student Management System ------")
    print("1. Add Student")
    print("2. Show Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        add_student()
    elif choice == "2":
        show_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        print("Thank you! Program exited 👋")
        break  
    else:
        print("Invalid choice! Please try again.\n")
