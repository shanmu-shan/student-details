import mysql.connector

# Database connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",     # update if you have a password
    database="student_detail"
)

cursor = db.cursor()

# Add new student
def add_student():
    name = input("Enter student name: ")
    age = int(input("Enter age: "))
    student_class = input("Enter class: ")
    marks = float(input("Enter marks: "))

    query = "INSERT INTO students (name, age, class, marks) VALUES (%s, %s, %s, %s)"
    values = (name, age, student_class, marks)

    cursor.execute(query, values)
    db.commit()

    print("\n✔ Student Added Successfully!\n")


# View all students
def view_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    print("\n----- Student List -----\n")
    for row in rows:
        print(f"ID: {row[0]} | Name: {row[1]} | Age: {row[2]} | Class: {row[3]} | Marks: {row[4]}")
    print()


# Search student by ID or Name
def search_student():
    print("\n1. Search by ID")
    print("2. Search by Name")
    choice = input("Choose: ")

    if choice == "1":
        sid = input("Enter student ID: ")
        cursor.execute("SELECT * FROM students WHERE id = %s", (sid,))
    elif choice == "2":
        name = input("Enter student name: ")
        cursor.execute("SELECT * FROM students WHERE name LIKE %s", ("%" + name + "%",))
    else:
        print("Invalid option.\n")
        return

    result = cursor.fetchall()

    if result:
        print("\n--- Search Result ---\n")
        for row in result:
            print(f"ID: {row[0]} | Name: {row[1]} | Age: {row[2]} | Class: {row[3]} | Marks: {row[4]}")
    else:
        print("\n❌ No student found.\n")

    print()


# Update student info
def update_student():
    sid = input("Enter student ID to update: ")

    cursor.execute("SELECT * FROM students WHERE id = %s", (sid,))
    if cursor.fetchone() is None:
        print("❌ Student not found.\n")
        return

    print("\nWhat do you want to update?")
    print("1. Name")
    print("2. Age")
    print("3. Class")
    print("4. Marks")

    choice = input("Choose: ")

    if choice == "1":
        new_value = input("Enter new name: ")
        field = "name"
    elif choice == "2":
        new_value = input("Enter new age: ")
        field = "age"
    elif choice == "3":
        new_value = input("Enter new class: ")
        field = "class"
    elif choice == "4":
        new_value = input("Enter new marks: ")
        field = "marks"
    else:
        print("Invalid choice.\n")
        return

    query = f"UPDATE students SET {field} = %s WHERE id = %s"
    cursor.execute(query, (new_value, sid))
    db.commit()

    print("\n✔ Student Updated Successfully!\n")


# Delete student
def delete_student():
    sid = input("Enter student ID to delete: ")

    cursor.execute("DELETE FROM students WHERE id = %s", (sid,))
    db.commit()

    print("\n🗑 Student Deleted.\n")


# Main menu
def main():
    while True:
        print("=== Student Management System ===")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid Input. Try again.\n")


main()
