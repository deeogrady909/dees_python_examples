import json
import os

# Base Employee class
class Employee:
    id = None
    filename = "employees5.txt"

    @staticmethod
    def increment_id():
        if not os.path.exists(Employee.filename):
            Employee.id = "1"
            return

        try:
            with open(Employee.filename, "r") as f:
                ids = [
                    int(emp["ID"])
                    for line in f
                    if (emp := json.loads(line)).get("ID")
                ]
                max_id = max(ids) if ids else 0
                Employee.id = str(max_id + 1)
        except Exception as e:
            print(f"Error reading file for ID increment: {e}")
            Employee.id = "1"

        print("Next ID = ", Employee.id)

    def __init__(self, name, age, address):
        self.name = name
        self.age = age
        Employee.increment_id()
        self.emp_id = Employee.id
        self.department = "General"
        self.address = address

    def get_details(self):
        return {
            "ID": self.emp_id,
            "name": self.name,
            "age": self.age,
            "Department": self.department,
            "Address": self.address
        }

    def display(self):
        print(
            f"ID: {self.emp_id} | Name: {self.name} | Age: {self.age} | Department: {self.department} | Address: {self.address}"
        )


class Programmer(Employee):
    def __init__(self, name, age, address, programming_languages):
        super().__init__(name, age, address)
        self.programming_languages = programming_languages
        self.department = "Programming"

    def display(self):
        super().display()
        print(f"Programming Languages: {', '.join(self.programming_languages)}")

    def get_details(self):
        data = super().get_details()
        data["Programming Languages"] = self.programming_languages
        return data


class LeadProgrammer(Programmer):
    def __init__(self, name, age, address, programming_languages, team):
        super().__init__(name, age, address, programming_languages)
        self.team = team
        self.job_title = "lead programmer"

    def display(self):
        super().display()
        print(f"Leads team: {self.team}")

    def get_details(self):
        data = super().get_details()
        data["Team"] = self.team
        return data


class Manager(Employee):
    def __init__(self, name, age, address, managed_departments):
        super().__init__(name, age, address)
        self.managed_departments = managed_departments
        self.department = "Management"
        self.job_title = "manager"

    def display(self):
        super().display()
        print(f"Manages Departments: {', '.join(self.managed_departments)}")

    def get_details(self):
        data = super().get_details()
        data["Managed Departments"] = self.managed_departments
        return data


class Marketing(Employee):
    def __init__(self, name, age, address, region):
        super().__init__(name, age, address)
        self.region = region
        self.department = "Marketing"
        self.job_title = "marketer"
    
    def display(self):
        super().display()
        print(f"Region: {self.region}")

    def get_details(self):
        data = super().get_details()
        data["Region"] = self.region
        return data
    

def delete_employee(filename=Employee.filename):
    print("\n-- Delete Employee --")
    emp_id = input("Enter ID of Employee you want to delete: ").strip()
    new_employees = []
    
    employee_found = False
    with open(filename, "r") as f:
        for line in f:
            try:
                emp = json.loads(line)
            except json.JSONDecodeError:
                continue  # Skip malformed lines
            
            #if emp["ID"] == emp_id:
            if emp.get("ID") == emp_id:
                print(f" Deleting {emp["name"]} {emp["Address"]}")
                employee_found = True
            else:
                new_employees.append(emp)
                
    #if  employee_found == False:
    if not employee_found:
        print("The Employee ID is not on file")
    
    with open(filename, "w") as nf:
        for employee in new_employees:
            json.dump(employee, nf)
            nf.write("\n")


def save_employee(employee, filename=Employee.filename):
    try:
        with open(filename, "a") as f:
            json.dump(employee.get_details(), f)
            f.write("\n")
    except Exception as e:
        print(f"Error saving employee: {e}")


def view_employees(filename=Employee.filename):
    try:
        with open(filename, "r") as f:
            for line in f:
                try:
                    emp = json.loads(line)
                except json.JSONDecodeError:
                    continue
                
                details = emp["name"]

                if emp["Department"] == "Programming":
                    if "Team" in emp:
                        details += f" leads the team: {emp['Team']}"
                    else:
                        details += " is a Programmer"
                    details += f" and specialises in {', '.join(emp['Programming Languages'])}"

                elif emp["Department"] == "Marketing":
                    details += f" is a Marketer assigned to region {emp['Region']}"

                elif emp["Department"] == "Management":
                    details += f" is manager of {', '.join(emp['Managed Departments'])}"
                
                details += f" and lives in {' '.join(emp['Address'])}"

                print(details)

    except (FileNotFoundError, PermissionError) as e:
        print(f"Error opening file. {e}")
        

def main():
    while True:
        print("\n=== HR Management System ===")
        print("1. Add New Employee")
        print("2. View All Employees")
        print("3. Search Employees by ID")
        print("4. Delete Employee by ID")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            search_employee()
        elif choice == "4":
            delete_employee()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


def search_employee(filename=Employee.filename):
    print("\n-- Search Employee --")
    emp_id = input("Enter ID of Employee you want to search for: ")
    
    with open(filename, "r") as f:
        for line in f:
            try:
                emp = json.loads(line)
            except json.JSONDecodeError:
                continue
            
            if emp["ID"] == emp_id:
                print(f" here are their details {emp}")
                #print(f" {emp["name"]} {emp["Address"]}")

def add_employee():
    print("\n-- Add New Employee --")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    #address = input("Enter street: ")
    number = input("Enter street number: ")
    street = input("Enter street name: ")
    city = input("Enter city name: ")
    address = (number, street, city)

    print("Select Department Type:")
    print("1. Programmer")
    print("2. Manager")
    print("3. Marketing")
    print("4. Lead Programmer")
    dept_choice = input("Enter choice (1-4): ")

    if dept_choice == "1":
        languages = input("Enter Programming Languages (comma separated): ").split(",")
        new_emp = Programmer(name, int(age), address, [lang.strip() for lang in languages])

    elif dept_choice == "2":
        departments = input("Enter Departments Managed (comma separated): ").split(",")
        new_emp = Manager(name, int(age), address, [d.strip() for d in departments])

    elif dept_choice == "3":
        region = input("Enter Region: ")
        new_emp = Marketing(name, int(age), address, region)

    elif dept_choice == "4":
        team = input("Enter Team They Lead: ")
        languages = input("Enter Programming Languages (comma separated): ").split(",")
        new_emp = LeadProgrammer(name, int(age), address, [lang.strip() for lang in languages], team)

    else:
        print("Invalid department choice.")
        return

    new_emp.display()
    save_employee(new_emp)
    print("Employee added successfully!")


if __name__ == "__main__":
    main()
