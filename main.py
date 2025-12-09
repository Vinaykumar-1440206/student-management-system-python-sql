
from database import create_table, get_connection
from tabulate import tabulate

def add_student():
    name = input("Enter student name: ")
    course = input("Enter course: ")
    marks = int(input("Enter marks: "))

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO students (name, course, marks) VALUES (?, ?, ?)",
        (name, course, marks)
    )
    conn.commit()
    conn.close()
    print("✅ Student added successfully!\n")

def view_students():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    conn.close()

    if rows:
        print(tabulate(rows, headers=["ID", "Name", "Course", "Marks"], tablefmt="grid"))
    else:
        print("No students found.\n")

def delete_student():
    student_id = int(input("Enter student ID to delete: "))

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    conn.close()
    print("✅ Student deleted (if ID existed).\n")

def menu():
    create_table()
    while True:
        print("\n=== Student Management System ===")
        print("1. Add Student")
        print("2. View Students")
        print("3. Delete Student")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    menu()
