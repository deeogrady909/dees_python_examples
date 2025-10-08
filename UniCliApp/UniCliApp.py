import uuid

# Core Entities
class Person:
    def __init__(self, name, email):
        self.id = str(uuid.uuid4())
        self.name = name
        self.email = email


class Student(Person):
    def __init__(self, name, email):
        super().__init__(name, email)
        self.enrolled_courses = []  # List of Course instances
        self.grades = {}  # course_id -> grade

    def enroll(self, course):
        if course not in self.enrolled_courses:
            self.enrolled_courses.append(course)
            course.students.append(self)
            print(f"{self.name} enrolled in {course.title}.")

    def assign_grade(self, course, grade):
        if course in self.enrolled_courses:
            self.grades[course.id] = grade

    def view_grades(self):
        for course in self.enrolled_courses:
            grade = self.grades.get(course.id, "N/A")
            print(f"{course.title}: {grade}")


class Instructor(Person):
    def __init__(self, name, email):
        super().__init__(name, email)
        self.courses = []

    def assign_course(self, course):
        self.courses.append(course)
        course.instructor = self


class Course:
    def __init__(self, title, department):
        self.id = str(uuid.uuid4())
        self.title = title
        self.department = department
        self.instructor = None
        self.students = []


class Department:
    def __init__(self, name):
        self.name = name
        self.courses = []

    def add_course(self, course):
        self.courses.append(course)


# CLI App
students = []
instructors = []
courses = []
departments = []

def find_course_by_title(title):
    return next((c for c in courses if c.title == title), None)

def find_student_by_name(name):
    return next((s for s in students if s.name == name), None)

def find_instructor_by_name(name):
    return next((i for i in instructors if i.name == name), None)

def main_menu():
    while True:
        print("\n--- University Management CLI ---")
        print("1. Add Student")
        print("2. Add Instructor")
        print("3. Create Course")
        print("4. Enroll Student in Course")
        print("5. Assign Instructor to Course")
        print("6. Assign Grade")
        print("7. View Student Grades")
        print("8. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Student Name: ")
            email = input("Student Email: ")
            students.append(Student(name, email))
        elif choice == "2":
            name = input("Instructor Name: ")
            email = input("Instructor Email: ")
            instructors.append(Instructor(name, email))
        elif choice == "3":
            title = input("Course Title: ")
            dept_name = input("Department Name: ")
            dept = next((d for d in departments if d.name == dept_name), None)
            if not dept:
                dept = Department(dept_name)
                departments.append(dept)
            course = Course(title, dept)
            courses.append(course)
            dept.add_course(course)
        elif choice == "4":
            student_name = input("Student Name: ")
            course_title = input("Course Title: ")
            student = find_student_by_name(student_name)
            course = find_course_by_title(course_title)
            if student and course:
                student.enroll(course)
        elif choice == "5":
            instructor_name = input("Instructor Name: ")
            course_title = input("Course Title: ")
            instructor = find_instructor_by_name(instructor_name)
            course = find_course_by_title(course_title)
            if instructor and course:
                instructor.assign_course(course)
                print(f"{instructor.name} assigned to {course.title}.")
        elif choice == "6":
            student_name = input("Student Name: ")
            course_title = input("Course Title: ")
            grade = input("Grade: ")
            student = find_student_by_name(student_name)
            course = find_course_by_title(course_title)
            if student and course:
                student.assign_grade(course, grade)
        elif choice == "7":
            student_name = input("Student Name: ")
            student = find_student_by_name(student_name)
            if student:
                student.view_grades()
        elif choice == "8":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main_menu()

