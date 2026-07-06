import csv
import os
from datetime import date

EMPLOYEE_FILE = "employees.csv"
ATTENDANCE_FILE = "attendance.csv"

# Create files if they don't exist
if not os.path.exists(EMPLOYEE_FILE):
    with open(EMPLOYEE_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Employee ID", "Employee Name"])

if not os.path.exists(ATTENDANCE_FILE):
    with open(ATTENDANCE_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Employee ID", "Employee Name", "Status"])


# Add Employee
def add_employee():
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")

    with open(EMPLOYEE_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([emp_id, name])

    print("Employee added successfully!")


# View Employees
def view_employees():
    print("\nEmployee List")
    with open(EMPLOYEE_FILE, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)


# Mark Attendance
def mark_attendance():
    emp_id = input("Enter Employee ID: ")

    found = False
    with open(EMPLOYEE_FILE, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            if row[0] == emp_id:
                found = True
                name = row[1]
                break

    if found:
        status = input("Enter Attendance (Present/Absent): ")

        with open(ATTENDANCE_FILE, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([date.today(), emp_id, name, status])

        print("Attendance marked successfully!")
    else:
        print("Employee not found.")


# View Attendance
def view_attendance():
    print("\nAttendance Records")
    with open(ATTENDANCE_FILE, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)


# Main Menu
while True:
    print("\n===== Employee Attendance System =====")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Mark Attendance")
    print("4. View Attendance")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_employee()
    elif choice == "2":
        view_employees()
    elif choice == "3":
        mark_attendance()
    elif choice == "4":
        view_attendance()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Try again.")