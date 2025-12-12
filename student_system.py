import mysql.connector

# ----------------------------
# DATABASE CONNECTION
# ----------------------------
def get_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",   # add password if you have one
        database="student_db"
    )
    return conn


# ----------------------------
# ADD STUDENT
# ----------------------------
def add_student(roll, name, course, marks):
    conn = get_connection()
    cur = conn.cursor()

    sql = "INSERT INTO students (roll_no, name, course, marks) VALUES (%s, %s, %s, %s)"
    cur.execute(sql, (roll, name, course, marks))

    conn.commit()
    conn.close()
    print("✔ Student added successfully!")


# ----------------------------
# VIEW STUDENTS
# ----------------------------
def view_students():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM students")
    result = cur.fetchall()

    print("\n--- Student List ---")
    for r in result:
        print(f"Roll: {r[0]}, Name: {r[1]}, Course: {r[2]}, Marks: {r[3]}")

    conn.close()


# ----------------------------
# DELETE STUDENT
# ----------------------------
def delete_student(roll):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM students WHERE roll_no = %s", (roll,))
    conn.commit()
    conn.close()
    print("✔ Student deleted!")


# ----------------------------
# MAIN MENU
# ----------------------------
while True:
    print("\n=== STUDENT MANAGEMENT SYSTEM ===")
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Exit")

    choice = int(input("\nEnter choice: "))

    if choice == 1:
        roll = int(input("Roll No: "))
        name = input("Name: ")
        course = input("Course: ")
        marks = int(input("Marks: "))
        add_student(roll, name, course, marks)

    elif choice == 2:
        view_students()

    elif choice == 3:
        roll = int(input("Enter Roll No to delete: "))
        delete_student(roll)

    elif choice == 4:
        print("Goodbye! 👋")
        break

    else:
        print("Invalid choice!")
