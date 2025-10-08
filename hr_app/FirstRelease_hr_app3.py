# UnsortedHiID_hr_app3.py

import ast
import os

# Base Employee class
class Employee:
    #company_name = "TechNova"  # Class variable shared by all
    # Class variables
    id = None
    filename = "employees6.txt"

    @staticmethod
    def increment_id():
    
        if not os.path.exists(Employee.filename):
            Employee.id = "1"
            return
        
        try:
            with open(Employee.filename, "r") as f:
                ids = [
                    int(ast.literal_eval(line)["ID"])
                    for line in f
                        if "ID" in ast.literal_eval(line)
            ]
            max_id = max(ids) if ids else 0
            Employee.id = str(max_id + 1)

        except Exception as e:
            print(f"Error reading file for ID increment: {e}")
            Employee.id = "1"

        # above replaces this section......
        #dict_array = []
        #with open(Employee.filename, "r") as f:
        #    for line in f.readlines():
        #        line_as_dict = ast.literal_eval(line)
        #        dict_array.append(line_as_dict)
        
        #high = int(dict_array[0]["ID"])
        #for emp_dict in dict_array:
        #    if int(emp_dict["ID"]) > high:
        #        high = int(emp_dict["ID"])
        #print("Highest id is ", high)
        
        #Employee.id = str(high + 1)
        print("Next ID = ", Employee.id)
        
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
        Employee.increment_id()
        self.emp_id = Employee.id
        self.department = "General"
        

    def get_details(self):
        #print(self.emp_id)
        self.employee_details = { "ID" : self.emp_id, "name" : self.name, "age" : self.age,  "Department" : self.department }
        return self.employee_details

    def display(self):
        print(f"ID: {self.emp_id} | Name: {self.name} | Age: {self.age} | Department: {self.department}")


# Subclasses
class Programmer(Employee):
    def __init__(self, name, age, programming_languages):
        super().__init__(name, age)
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
    def __init__(self, name, age, programming_languages, team):
        super().__init__(name, age, programming_languages)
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
    def __init__(self, name, age, managed_departments):
        super().__init__(name, age)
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
    def __init__(self, name, age, region):
        super().__init__(name, age)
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
def save_employee(employee, filename=Employee.filename):
    try:
        with open(filename, "a") as f:
            f.write(str(employee.get_details()) + "\n")
    except Exception as e:
        print(f"Error saving employee: {e}")

def view_employees(filename=Employee.filename):
    try:
        with open(Employee.filename, "r") as f:
            lines = f.readlines()
            for line in lines:
                line_as_dict = ast.literal_eval(line)
                details_str = line_as_dict["name"]
            
                if line_as_dict["Department"] == "Programming":
                    if "Team" in line_as_dict.keys():
                        details_str += f" leads the team: {line_as_dict['Team']}"
                    else:
                        details_str += f" is a Programmer "
                        
                    details_str += f" and specialises in {', '.join(line_as_dict['Programming Languages'])}"
                    # above line replaced this section...                 
                    #langs = line_as_dict["Programming Languages"]
                    #details_str+=" and specialises in "
                    #for lang in langs:
                    #    details_str += lang + ","
                        
                elif line_as_dict["Department"] == "Marketing":
                    #region = line_as_dict["Region"]
                    #details_str += " is a Marketer assigned to region " + region
                    details_str += f" is a Marketer assigned to region {line_as_dict['Region']} "
                    
                elif line_as_dict["Department"] == "Management":
                    #managed_departments = line_as_dict["Managed Departments"]
                    #details_str += " is manager of "
                    details_str += f" is manager of {', '.join(line_as_dict['Managed Departments'])}"
                    
                    #{line_as_dict['Managed Departments']}" 
                    #for department in managed_departments:
                    #    details_str += department + ","
                                             
                print(details_str)

    except (FileNotFoundError, PermissionError) as e:
        print(f"Error opening file. {e}")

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

    print("Select Department Type:")
    print("1. Programmer")
    print("2. Manager")
    print("3. Marketing")
    print("4. Lead Programmer")
    dept_choice = input("Enter choice (1-4): ")

    if dept_choice == '1':
        languages = input("Enter Programming Languages (comma separated): ").split(",")
        new_emp = Programmer(name, int(age), [lang.strip() for lang in languages])
    elif dept_choice == '2':
        departments = input("Enter Departments Managed (comma separated): ").split(",")
        new_emp = Manager(name, int(age), [dept.strip() for dept in departments])
    elif dept_choice == '3':
        region = input("Enter Region: ")
        new_emp = Marketing(name, int(age), region)
    elif dept_choice == '4':
        team = input("Enter Team They Lead: ")
        languages = input("Enter Programming Languages (comma separated): ").split(",")
        new_emp = LeadProgrammer(name, int(age), [lang.strip() for lang in languages], team)
    else:
        print("Invalid department choice.")
        return

    new_emp.display()
    save_employee(new_emp)
    print("Employee added successfully!")

# Entry point
if __name__ == "__main__":
    main()

