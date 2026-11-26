# Assignment 2

import csv
import os


class Employee:

    def __init__(self):
        self.filename = "employee.csv"
        self.fields = ["ID", "Name", "Department", "Salary"]

        if not os.path.exists(self.filename):
            with open(self.filename, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(self.fields)

    # Adding employee
    def add_employee(self):
        emp_id = input("Enter Employee ID: ")

        with open(self.filename, "r") as f:
            reader = csv.DictReader(f)

            for row in reader:
                if row["ID"] == emp_id:
                    print("Employee already exists!")
                    return

        name = input("Enter Name: ")
        dept = input("Enter Department: ")
        salary = input("Enter Salary: ")

        with open(self.filename, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([emp_id, name, dept, salary])

        print("Employee added successfully!")

    # Display employees
    def view_employees(self):
        with open(self.filename, "r") as f:
            reader = csv.reader(f)

            print("\nEmployee Records")
            print("----------------------------------------")

            for row in reader:
                print(" | ".join(row))

    # Update employee
    def update_employee(self):
        emp_id = input("Enter Employee ID to update: ")
        found = False

        with open(self.filename, "r") as f:
            employees = list(csv.DictReader(f))

        for emp in employees:
            if emp["ID"] == emp_id:
                emp["Name"] = input("Enter New Name: ")
                emp["Department"] = input("Enter New Department: ")
                emp["Salary"] = input("Enter New Salary: ")
                found = True
                break

        if found:
            with open(self.filename, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=self.fields)
                writer.writeheader()
                writer.writerows(employees)

            print("Employee updated successfully!")
        else:
            print("Employee not found!")

    # Delete employee
    def delete_employee(self):
        emp_id = input("Enter Employee ID to delete: ")
        found = False

        with open(self.filename, "r") as f:
            employees = list(csv.DictReader(f))

        for emp in employees:
            if emp["ID"] == emp_id:
                employees.remove(emp)
                found = True
                break

        if found:
            with open(self.filename, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=self.fields)
                writer.writeheader()
                writer.writerows(employees)

            print("Employee deleted successfully!")
        else:
            print("Employee not found!")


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
        print("Exiting program...")
        break

    else:
        print("Invalid choice!")
