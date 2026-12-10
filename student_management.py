# ==========================================
# STUDENT MANAGEMENT SYSTEM
# ==========================================

import json

students = []


# ==========================================
# VALIDATION FUNCTIONS
# ==========================================

def student_id_exists(student_id):

    for student in students:

        if student["id"] == student_id:

            return True

    return False


def get_valid_age():

    while True:

        try:

            age = int(input("Enter Age: "))

            if age > 0 and age <= 100:

                return age

            else:

                print("Age must be between 1 and 100.")

        except ValueError:

            print("Invalid input! Please enter a number.")


def get_valid_gpa():

    while True:

        try:

            gpa = float(input("Enter GPA: "))

            if gpa >= 0 and gpa <= 4:

                return gpa

            else:

                print("GPA must be between 0.0 and 4.0.")

        except ValueError:

            print("Invalid input! Please enter a number.")


def get_valid_semester():

    while True:

        try:

            semester = int(input("Enter Semester: "))

            if semester >= 1 and semester <= 8:

                return semester

            else:

                print("Semester must be between 1 and 8.")

        except ValueError:

            print("Invalid input! Please enter a number.")


def get_valid_marks(subject):

    while True:

        try:

            marks = float(input(f"{subject}: "))

            if marks >= 0 and marks <= 100:

                return marks

            else:

                print("Marks must be between 0 and 100.")

        except ValueError:

            print("Invalid input! Please enter a number.")


def get_valid_attendance():

    while True:

        try:

            total_classes = int(
                input("Enter total classes: ")
            )

            attended_classes = int(
                input("Enter attended classes: ")
            )

            if total_classes <= 0:

                print("Total classes must be greater than 0.")
                continue

            if attended_classes < 0:

                print("Attended classes cannot be negative.")
                continue

            if attended_classes > total_classes:

                print(
                    "Attended classes cannot be greater "
                    "than total classes."
                )

                continue

            return total_classes, attended_classes

        except ValueError:

            print("Invalid input! Please enter numbers.")


# ==========================================
# FUNCTION: SHOW MENU
# ==========================================

def show_menu():

    print("\n======================================")
    print("       STUDENT MANAGEMENT SYSTEM")
    print("======================================")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Student Results")
    print("7. Attendance Management")
    print("8. GPA Calculator")
    print("9. Department Filter")
    print("10. Sort Students")
    print("11. Statistics / Dashboard")
    print("12. Save / Load Data")
    print("13. Exit")
    print("======================================")


# ==========================================
# FUNCTION: ADD STUDENT
# ==========================================

def add_student():

    print("\n========== ADD STUDENT ==========")

    while True:

        student_id = input("Enter Student ID: ")

        if student_id == "":
            print("Student ID cannot be empty.")
            continue

        if student_id_exists(student_id):

            print("Student ID already exists! ❌")
            continue

        break

    name = input("Enter Name: ")

    while name.strip() == "":

        print("Name cannot be empty.")

        name = input("Enter Name: ")

    age = get_valid_age()

    gender = input("Enter Gender: ")

    while gender.strip() == "":

        print("Gender cannot be empty.")

        gender = input("Enter Gender: ")

    department = input("Enter Department: ")

    while department.strip() == "":

        print("Department cannot be empty.")

        department = input("Enter Department: ")

    semester = get_valid_semester()

    gpa = get_valid_gpa()

    student = {

        "id": student_id,
        "name": name,
        "age": age,
        "gender": gender,
        "department": department,
        "semester": semester,
        "gpa": gpa,
        "results": {},
        "attendance": {}
    }

    students.append(student)

    print("\nStudent added successfully! ✅")


# ==========================================
# FUNCTION: VIEW STUDENTS
# ==========================================

def view_students():

    print("\n========== ALL STUDENTS ==========")

    if len(students) == 0:

        print("No students found.")
        return

    for student in students:

        print("--------------------------------------")
        print("Student ID :", student["id"])
        print("Name       :", student["name"])
        print("Age        :", student["age"])
        print("Gender     :", student["gender"])
        print("Department :", student["department"])
        print("Semester   :", student["semester"])
        print("GPA        :", student["gpa"])

    print("--------------------------------------")


# ==========================================
# FUNCTION: SEARCH STUDENT
# ==========================================

def search_student():

    print("\n========== SEARCH STUDENT ==========")

    search_id = input("Enter Student ID to search: ")

    for student in students:

        if student["id"] == search_id:

            print("\n========== STUDENT FOUND ==========")

            print("Student ID :", student["id"])
            print("Name       :", student["name"])
            print("Age        :", student["age"])
            print("Gender     :", student["gender"])
            print("Department :", student["department"])
            print("Semester   :", student["semester"])
            print("GPA        :", student["gpa"])

            return

    print("\nStudent not found. ❌")


# ==========================================
# FUNCTION: UPDATE STUDENT
# ==========================================

def update_student():

    print("\n========== UPDATE STUDENT ==========")

    update_id = input("Enter Student ID to update: ")

    for student in students:

        if student["id"] == update_id:

            print("\nStudent Found! ✅")

            print("1. Update Name")
            print("2. Update Age")
            print("3. Update Gender")
            print("4. Update Department")
            print("5. Update Semester")
            print("6. Update GPA")

            choice = input("\nEnter what you want to update: ")

            if choice == "1":

                name = input("Enter new name: ")

                while name.strip() == "":

                    print("Name cannot be empty.")

                    name = input("Enter new name: ")

                student["name"] = name

                print("Name updated successfully! ✅")

            elif choice == "2":

                student["age"] = get_valid_age()

                print("Age updated successfully! ✅")

            elif choice == "3":

                gender = input("Enter new gender: ")

                while gender.strip() == "":

                    print("Gender cannot be empty.")

                    gender = input("Enter new gender: ")

                student["gender"] = gender

                print("Gender updated successfully! ✅")

            elif choice == "4":

                department = input("Enter new department: ")

                while department.strip() == "":

                    print("Department cannot be empty.")

                    department = input("Enter new department: ")

                student["department"] = department

                print("Department updated successfully! ✅")

            elif choice == "5":

                student["semester"] = get_valid_semester()

                print("Semester updated successfully! ✅")

            elif choice == "6":

                student["gpa"] = get_valid_gpa()

                print("GPA updated successfully! ✅")

            else:

                print("Invalid update choice.")

            return

    print("\nStudent not found. ❌")


# ==========================================
# FUNCTION: DELETE STUDENT
# ==========================================

def delete_student():

    print("\n========== DELETE STUDENT ==========")

    delete_id = input("Enter Student ID to delete: ")

    for student in students:

        if student["id"] == delete_id:

            print("\nStudent Found:")

            print("Student ID :", student["id"])
            print("Name       :", student["name"])
            print("Department :", student["department"])

            confirm = input(
                "\nAre you sure you want to delete this student? (yes/no): "
            )

            if confirm.lower() == "yes":

                students.remove(student)

                print("\nStudent deleted successfully! ✅")

            else:

                print("\nDelete operation cancelled.")

            return

    print("\nStudent not found. ❌")


# ==========================================
# FUNCTION: STUDENT RESULTS
# ==========================================

def student_results():

    print("\n========== STUDENT RESULTS ==========")

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:

            print("\nStudent Found! ✅")
            print("Name:", student["name"])

            print("\nEnter marks for the following subjects:")

            mathematics = get_valid_marks("Mathematics")
            programming = get_valid_marks("Programming")
            database = get_valid_marks("Database")
            networking = get_valid_marks("Networking")

            student["results"] = {

                "Mathematics": mathematics,
                "Programming": programming,
                "Database": database,
                "Networking": networking
            }

            total = (
                mathematics
                + programming
                + database
                + networking
            )

            percentage = (total / 400) * 100

            if percentage >= 80:

                grade = "A"

            elif percentage >= 70:

                grade = "B"

            elif percentage >= 60:

                grade = "C"

            elif percentage >= 50:

                grade = "D"

            else:

                grade = "F"

            print("\n========== RESULT ==========")

            print("Student Name :", student["name"])
            print("Student ID   :", student["id"])

            print("-----------------------------")

            print("Mathematics  :", mathematics)
            print("Programming  :", programming)
            print("Database     :", database)
            print("Networking   :", networking)

            print("-----------------------------")

            print("Total Marks  :", total, "/ 400")
            print("Percentage   :", percentage, "%")
            print("Grade        :", grade)

            print("=============================")

            return

    print("\nStudent not found. ❌")


# ==========================================
# FUNCTION: ATTENDANCE
# ==========================================

def attendance_management():

    print("\n========== ATTENDANCE MANAGEMENT ==========")

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:

            print("\nStudent Found! ✅")
            print("Name:", student["name"])

            total_classes, attended_classes = get_valid_attendance()

            absent_classes = total_classes - attended_classes

            percentage = (
                attended_classes / total_classes
            ) * 100

            if percentage >= 75:

                status = "Good"

            else:

                status = "Low"

            student["attendance"] = {

                "total_classes": total_classes,
                "attended_classes": attended_classes,
                "absent_classes": absent_classes,
                "percentage": percentage,
                "status": status
            }

            print("\n========== ATTENDANCE REPORT ==========")

            print("Student Name     :", student["name"])
            print("Student ID       :", student["id"])
            print("Total Classes    :", total_classes)
            print("Attended Classes :", attended_classes)
            print("Absent Classes   :", absent_classes)
            print("Attendance       :", round(percentage, 2), "%")
            print("Status           :", status)

            print("========================================")

            return

    print("\nStudent not found. ❌")


# ==========================================
# FUNCTION: GPA CALCULATOR
# ==========================================

def gpa_calculator():

    print("\n========== GPA CALCULATOR ==========")

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:

            print("\nStudent Found! ✅")
            print("Name:", student["name"])

            print("\nEnter marks for 4 subjects:")

            mathematics = get_valid_marks("Mathematics")
            programming = get_valid_marks("Programming")
            database = get_valid_marks("Database")
            networking = get_valid_marks("Networking")

            def get_grade_point(marks):

                if marks >= 85:
                    return 4.0

                elif marks >= 80:
                    return 3.7

                elif marks >= 75:
                    return 3.3

                elif marks >= 70:
                    return 3.0

                elif marks >= 65:
                    return 2.7

                elif marks >= 60:
                    return 2.3

                elif marks >= 55:
                    return 2.0

                elif marks >= 50:
                    return 1.7

                else:
                    return 0.0

            math_gp = get_grade_point(mathematics)
            programming_gp = get_grade_point(programming)
            database_gp = get_grade_point(database)
            networking_gp = get_grade_point(networking)

            gpa = (
                math_gp
                + programming_gp
                + database_gp
                + networking_gp
            ) / 4

            student["gpa"] = round(gpa, 2)

            print("\n========== GPA RESULT ==========")

            print("Student Name :", student["name"])
            print("Student ID   :", student["id"])

            print("--------------------------------")

            print("Mathematics  :", math_gp)
            print("Programming  :", programming_gp)
            print("Database     :", database_gp)
            print("Networking   :", networking_gp)

            print("--------------------------------")

            print("Final GPA    :", student["gpa"])

            print("================================")

            return

    print("\nStudent not found. ❌")


# ==========================================
# FUNCTION: DEPARTMENT FILTER
# ==========================================

def department_filter():

    print("\n========== DEPARTMENT FILTER ==========")

    department = input("Enter Department: ")

    found = False

    for student in students:

        if student["department"].lower() == department.lower():

            print("\n--------------------------------------")

            print("Student ID :", student["id"])
            print("Name       :", student["name"])
            print("Department :", student["department"])
            print("Semester   :", student["semester"])
            print("GPA        :", student["gpa"])

            found = True

    if found == False:

        print("\nNo students found in this department. ❌")


# ==========================================
# FUNCTION: SORT STUDENTS
# ==========================================

def sort_students():

    print("\n========== SORT STUDENTS ==========")

    print("1. Sort by Name")
    print("2. Sort by GPA")
    print("3. Sort by Age")
    print("4. Sort by Student ID")

    choice = input("\nEnter your choice: ")

    if len(students) == 0:

        print("\nNo students found. ❌")
        return

    if choice == "1":

        sorted_students = sorted(
            students,
            key=lambda student: student["name"].lower()
        )

        print("\nStudents sorted by Name:")

    elif choice == "2":

        sorted_students = sorted(
            students,
            key=lambda student: float(student["gpa"]),
            reverse=True
        )

        print("\nStudents sorted by GPA (Highest to Lowest):")

    elif choice == "3":

        sorted_students = sorted(
            students,
            key=lambda student: int(student["age"])
        )

        print("\nStudents sorted by Age (Youngest to Oldest):")

    elif choice == "4":

        sorted_students = sorted(
            students,
            key=lambda student: student["id"]
        )

        print("\nStudents sorted by Student ID:")

    else:

        print("\nInvalid sorting choice. ❌")
        return

    print("\n======================================")

    for student in sorted_students:

        print("--------------------------------------")

        print("Student ID :", student["id"])
        print("Name       :", student["name"])
        print("Age        :", student["age"])
        print("Department :", student["department"])
        print("GPA        :", student["gpa"])

    print("======================================")


# ==========================================
# FUNCTION: STATISTICS DASHBOARD
# ==========================================

def statistics_dashboard():

    print("\n========== STUDENT DASHBOARD ==========")

    if len(students) == 0:

        print("No students available.")
        return

    total_students = len(students)

    total_gpa = 0
    total_age = 0

    highest_gpa = 0
    lowest_gpa = 4.0

    male_students = 0
    female_students = 0

    departments = []

    for student in students:

        gpa = float(student["gpa"])
        age = int(student["age"])

        total_gpa += gpa
        total_age += age

        if gpa > highest_gpa:

            highest_gpa = gpa

        if gpa < lowest_gpa:

            lowest_gpa = gpa

        if student["gender"].lower() == "male":

            male_students += 1

        elif student["gender"].lower() == "female":

            female_students += 1

        if student["department"] not in departments:

            departments.append(student["department"])

    average_gpa = total_gpa / total_students
    average_age = total_age / total_students

    print("\n========================================")
    print("           STUDENT DASHBOARD")
    print("========================================")

    print("Total Students       :", total_students)
    print("Average GPA          :", round(average_gpa, 2))
    print("Highest GPA          :", highest_gpa)
    print("Lowest GPA           :", lowest_gpa)
    print("Average Age          :", round(average_age, 2))
    print("Total Departments    :", len(departments))
    print("Male Students        :", male_students)
    print("Female Students      :", female_students)

    print("========================================")


# ==========================================
# FUNCTION: SAVE DATA
# ==========================================

def save_data():

    print("\n========== SAVE DATA ==========")

    try:

        with open("students.json", "w") as file:

            json.dump(students, file, indent=4)

        print("Student data saved successfully! ✅")

    except Exception as e:

        print("Error while saving data:", e)


# ==========================================
# FUNCTION: LOAD DATA
# ==========================================

def load_data():

    global students

    print("\n========== LOAD DATA ==========")

    try:

        with open("students.json", "r") as file:

            students = json.load(file)

        print("Student data loaded successfully! ✅")

    except FileNotFoundError:

        print("No saved data found.")

    except json.JSONDecodeError:

        print("The data file is empty or corrupted. ❌")

    except Exception as e:

        print("Error while loading data:", e)


# ==========================================
# LOAD DATA WHEN PROGRAM STARTS
# ==========================================

load_data()


# ==========================================
# MAIN PROGRAM
# ==========================================

while True:

    show_menu()

    choice = input("Enter your choice: ")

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

        student_results()

    elif choice == "7":

        attendance_management()

    elif choice == "8":

        gpa_calculator()

    elif choice == "9":

        department_filter()

    elif choice == "10":

        sort_students()

    elif choice == "11":

        statistics_dashboard()

    elif choice == "12":

        print("\n========== SAVE / LOAD DATA ==========")
        print("1. Save Data")
        print("2. Load Data")

        data_choice = input("Enter your choice: ")

        if data_choice == "1":

            save_data()

        elif data_choice == "2":

            load_data()

        else:

            print("Invalid choice.")

    elif choice == "13":

        save_data()

        print("\nThank you for using Student Management System! 👋")

        break

    else:

        print("\nInvalid choice! Please select a number from 1 to 13.")