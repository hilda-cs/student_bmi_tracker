"""Command-line interface for Student BMI Tracker."""

import matplotlib.pyplot as plt

from calculations import calculate_bmi, get_bmi_status, validate_measurement
from storage import load_students_from_file, save_students_to_file


def _read_positive_measurement(prompt, label):
    while True:
        try:
            return validate_measurement(input(prompt).strip(), label)
        except ValueError as exc:
            print(f"Invalid {label.lower()}: {exc}")


def add_student(students):
    print(" --- Add New Student ---")

    while True:
        try:
            student_id = int(input("Enter Student ID: ").strip())
            if any(student["ID"] == student_id for student in students):
                print("A student with this ID already exists. Try another ID.")
                continue
            break
        except ValueError:
            print("Invalid ID! Please enter a whole number.")

    while True:
        name = input("Enter Student Name: ").strip()
        if name:
            break
        print("Name cannot be empty.")

    while True:
        print("Select Gender:")
        print("1. Female")
        print("2. Male")
        gender_choice = input("Enter choice (1 or 2): ").strip()
        if gender_choice == "1":
            gender = "Female"
            break
        if gender_choice == "2":
            gender = "Male"
            break
        print("Invalid choice! Please enter 1 or 2.")

    while True:
        try:
            age = int(input("Enter Age (in full years): ").strip())
            if 2 <= age <= 65:
                break
            print("Age must be between 2 and 65 years for this tracker.")
        except ValueError:
            print("Invalid age! Please enter a whole number.")

    height = _read_positive_measurement("Enter Height in cm: ", "Height")
    weight = _read_positive_measurement("Enter Weight in kg: ", "Weight")

    bmi = calculate_bmi(weight, height)
    status = get_bmi_status(bmi)
    student = {
        "ID": student_id,
        "Name": name,
        "Gender": gender,
        "Age": age,
        "Height": height,
        "Weight": weight,
        "BMI": bmi,
        "Status": status,
    }
    students.append(student)
    save_students_to_file(students)
    print(f"Student '{name}' added successfully! Calculated BMI: {bmi} ({status})")


def _health_tag(student):
    return "[Healthy range]" if student["Status"] == "Healthy weight" else "[Outside healthy range]"


def view_students(students):
    print(" --- Student Records --- ")
    if not students:
        print("No student records found.")
        return

    print("-" * 88)
    print(f"{'ID':<6} {'Name':<18} {'Gender':<8} {'Age':<5} {'Height(cm)':<11} {'Weight(kg)':<12} {'BMI (Status)'}")
    print("-" * 88)
    for student in students:
        bmi_display = f"{student['BMI']} {_health_tag(student)}"
        print(f"{student['ID']:<6} {student['Name']:<18} {student['Gender']:<8} {student['Age']:<5} "
              f"{student['Height']:<11.2f} {student['Weight']:<12.1f} {bmi_display}")
    print("-" * 88)


def _read_student_id(prompt):
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Invalid ID! Please enter a whole number.")


def search_student(students):
    print("--- Search Student ---")
    if not students:
        print("No records available to search.")
        return
    student_id = _read_student_id("Enter Student ID to search: ")
    for student in students:
        if student["ID"] == student_id:
            print("Student Found:")
            print(f"ID:     {student['ID']}")
            print(f"Name:   {student['Name']}")
            print(f"Gender: {student['Gender']}")
            print(f"Age:    {student['Age']}")
            print(f"Height: {student['Height']} cm")
            print(f"Weight: {student['Weight']} kg")
            print(f"BMI:    {student['BMI']} {_health_tag(student)}")
            print(f"Status: {student['Status']}")
            return
    print("Student not found with that ID.")


def delete_student(students):
    print("--- Delete Student ---")
    if not students:
        print("No records available to delete.")
        return
    student_id = _read_student_id("Enter Student ID to delete: ")
    for index, student in enumerate(students):
        if student["ID"] == student_id:
            removed = students.pop(index)
            save_students_to_file(students)
            print(f"Student '{removed['Name']}' (ID: {student_id}) deleted successfully.")
            return
    print("Student not found with that ID.")


def plot_class_health(students):
    """Show a pie chart of the stored BMI category distribution."""
    if not students:
        print("No student data available to plot.")
        return
    counts = {}
    for student in students:
        status = student["Status"]
        counts[status] = counts.get(status, 0) + 1
    plt.figure(figsize=(7, 6))
    plt.pie(list(counts.values()), labels=list(counts.keys()), autopct="%1.1f%%", startangle=140)
    plt.title("Class Health & BMI Distribution")
    plt.tight_layout()
    plt.show()


def main():
    students = load_students_from_file()
    while True:
        print("*" * 40)
        print("Welcome to <<Student Health Tracker>>".center(40))
        print("*" * 40)
        print("1. Add New Student")
        print("2. View All Students")
        print("3. Search Student by ID")
        print("4. Delete Student by ID")
        print("5. Plot Class Health Distribution")
        print("0. Exit")
        choice = input("Enter your choice (1-0): ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            plot_class_health(students)
        elif choice == "0":
            print("Thank you!")
            break
        else:
            print("Invalid choice! Please enter a number from 0 to 5.")


if __name__ == "__main__":
    main()
