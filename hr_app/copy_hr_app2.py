# hr_app2.py

import os
import ast

# Base Employee class
class Employee:
    company_name = "TechNova"  # Class variable shared by all employees

    def __init__(self, name, age, emp_id):
        self.name = name
        self.age = age
        self.emp_id = emp_id
        self.department = "General"

    def get_details(self):
        self.employee_details = { "ID" : self.emp_id, "name" : self.name, "age" : self.age,  "Department" : self.department }
        return self.employee_details

    def display(self):
        print(f"ID: {self.emp_id} | Name: {self.name} | Age: {self.age} | Department: {self.department}")


# Subclasses
class Programmer(Employee):
    def __init__(self, name, age, emp_id, programming_languages):
        super().__init__(name, age, emp_id)
        self.programming_languages = programming_languages  # List of languages
        self.department = "Programming"

    def display(self):
        super().display()
        print(f"Programming Languages: {', '.join(self.programming_languages)}")
        
    def get_details(self):        
        employee_details_dict = super().get_details()
        employee_details_dict["Programming Languages"] = self.programming_languages
        return employee_details_dict
    
        
class LeadProgrammer(Programmer):
    def __init__(self, name, age, emp_id, programming_languages, team):
        super().__init__(name, age, emp_id, programming_languages)
        self.team = team
        self.job_title = "lead programmer"
        
    def display(self):
        super().display()
        print(f"Leads team: {self.team}")
        
    def get_details(self):
        employee_details_dict = super().get_details()
        employee_details_dict["Team"] = self.team
        return employee_details_dict

class Manager(Employee):
    def __init__(self, name, age, emp_id, managed_departments):
        super().__init__(name, age, emp_id)
        self.managed_departments = managed_departments  # List of departments
        self.department = "Management"
        self.job_title = "manager"

    def display(self):
        super().display()
        print(f"Manages Departments: {', '.join(self.managed_departments)}")
        
    def get_details(self):        
        employee_details_dict = super().get_details()
        employee_details_dict["Managed Departments"] = self.managed_departments
        return employee_details_dict
        

class Marketing(Employee):
    def __init__(self, name, age, emp_id, region):
        super().__init__(name, age, emp_id)
        self.region = region
        self.department = "Marketing"
        self.job_title = "marketer"

    def display(self):
        super().display()
        print(f"Region: {self.region}")
    
    def get_details(self):        
        employee_details_dict = super().get_details()
        employee_details_dict["Region"] = self.region
        return employee_details_dict
        

# Functions to save and load employees
def save_employee(employee, filename="employees2.txt"):
    try:
        with open(filename, "a") as f:
            f.write(str(employee.get_details()) + "\n")
    except Exception as e:
        print(f"Error saving employee: {e}")

def load_employees(filename="employees2.txt"):
    #employees = []
    if not os.path.exists(filename):
        return employees  # No file yet

    try:
        with open(filename, "r") as f:
            lines = f.readlines()
            for line in lines:
                print(line)
                line_as_dict = ast.literal_eval(line)
                
                name = line_as_dict["name"]
                print(name)
                
                details_str = name

                #output_str = "{name} "

                if line_as_dict["Department"] == "Programming":
                    if "Team" in line_as_dict.keys():
                        team = line_as_dict["Team"]
                        print("Is Lead Programmer of", team)
                        
                        details_str+="Is Lead Programmer of" + team
                    else:
                        print("Is a Programmer")
                        
                        
                    langs = line_as_dict["Programming Languages"]
                    for lang in langs:
                        print("and specialises in ", lang)
                        
                elif line_as_dict["Department"] == "Marketing":
                    region = line_as_dict["Region"]
                    print("Is a Marketer assigned to region", region)
                    
                elif line_as_dict["Department"] == "Management":
                    managed_departments = line_as_dict["Managed Departments"]
                    for department in managed_departments:
                        print("Is manager of", department)
                        
                print(details_str)
                
         
    except Exception as e:
        print(f"Error loading employees: {e}")
    
    #return employees

# Main Menu
def main():
    while True:
        print("\n=== HR Management System ===")
        print("1. Add New Employee")
        print("2. View All Employees")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == '1':
            add_employee()
        elif choice == '2':
            view_employees()
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

# Add a new employee
def add_employee():
    print("\n-- Add New Employee --")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    emp_id = input("Enter Employee ID: ")

    print("Select Department Type:")
    print("1. Programmer")
    print("2. Manager")
    print("3. Marketing")
    print("4. Lead Programmer")
    dept_choice = input("Enter choice (1-4): ")

    if dept_choice == '1':
        languages = input("Enter Programming Languages (comma separated): ").split(",")
        new_emp = Programmer(name, int(age), emp_id, [lang.strip() for lang in languages])
    elif dept_choice == '2':
        departments = input("Enter Departments Managed (comma separated): ").split(",")
        new_emp = Manager(name, int(age), emp_id, [dept.strip() for dept in departments])
    elif dept_choice == '3':
        region = input("Enter Region: ")
        new_emp = Marketing(name, int(age), emp_id, region)
    elif dept_choice == '4':
        team = input("Enter Team They Lead: ")
        languages = input("Enter Programming Languages (comma separated): ").split(",")
        new_emp = LeadProgrammer(name, int(age), emp_id, [lang.strip() for lang in languages], team)
    else:
        print("Invalid department choice.")
        return

    new_emp.display()
    save_employee(new_emp)
    print("Employee added successfully!")

# View all employees
def view_employees():
    print("\n-- All Employees --")
    employees = load_employees()
    if not employees:
        print("No employee records found.")
        return

    for emp in employees:
        print(f"ID: {emp['emp_id']} | Name: {emp['name']} | Age: {emp['age']} | Department: {emp['department']}")

# Entry point
if __name__ == "__main__":
    main()

