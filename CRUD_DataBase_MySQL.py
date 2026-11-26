# Assignment 4

import mysql.connector


class Employee:

    def __init__(self):
        self.con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="your_password",
            database="employee_db"
        )

        self.cur = self.con.cursor()

    # Add employee
    def add_employee(self):
        emp_id = int(input("Enter Employee ID: "))

        self.cur.execute("SELECT * FROM employee WHERE id=%s", (emp_id,))

        if self.cur.fetchone():
            print("Employee already exists!")
            return

        name = input("Enter Name: ")
        dept = input("Enter Department: ")
        salary = float(input("Enter Salary: "))

        self.cur.execute(
            "INSERT INTO employee VALUES (%s, %s, %s, %s)",
            (emp_id, name, dept, salary)
        )

        self.con.commit()
        print("Employee added successfully!")

    # View employees
    def view_employees(self):
        self.cur.execute("SELECT * FROM employee")
        employees = self.cur.fetchall()

        if not employees:
            print("No employees found!")
            return

        print("\nEmployee Records")
        print("----------------------------------------")
        print("ID | Name | Department | Salary")

        for emp in employees:
            print(*emp, sep=" | ")

    # Update employee
    def update_employee(self):
        emp_id = int(input("Enter Employee ID to update: "))

        self.cur.execute("SELECT * FROM employee WHERE id=%s", (emp_id,))

        if not self.cur.fetchone():
            print("Employee not found!")
            return

        name = input("Enter New Name: ")
        dept = input("Enter New Department: ")
        salary = float(input("Enter New Salary: "))

        self.cur.execute(
            "UPDATE employee SET name=%s, department=%s, salary=%s WHERE id=%s",
            (name, dept, salary, emp_id)
        )

        self.con.commit()
        print("Employee updated successfully!")

    # Delete employee
    def delete_employee(self):
        emp_id = int(input("Enter Employee ID to delete: "))

        self.cur.execute("DELETE FROM employee WHERE id=%s", (emp_id,))
        self.con.commit()

        if self.cur.rowcount > 0:
            print("Employee deleted successfully!")
        else:
            print("Employee not found!")

    def close(self):
        self.cur.close()
        self.con.close()


emp = Employee()

while True:
    print("\n----- Employee Management System -----")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Update Employee")
    print("4. Delete Employee")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        emp.add_employee()

    elif choice == "2":
        emp.view_employees()

    elif choice == "3":
        emp.update_employee()

    elif choice == "4":
        emp.delete_employee()

    elif choice == "5":
        emp.close()
        print("Exiting program...")
        break

    else:
        print("Invalid choice!")
