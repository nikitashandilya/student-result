

# =========================================
# Project: Student Result & Report System
# Language: Python
# =========================================

# Subjects (Tuple - fixed values)
subjects = ("Maths", "Science", "Social Studies", "English", "Hindi")


class StudentResultSystem:
    def __init__(self):
        # List to store all students
        self.students = []

        # Set to store unique student IDs
        self.student_ids = set()

    # -------------------------------
    # Student Entry Module
    # -------------------------------
    def add_student(self):
        print("\n--- Add Student ---")

        student_id = input("Enter Student ID: ")

        if student_id in self.student_ids:
            print("Student ID already exists!")
            return

        name = input("Enter Student Name: ")

        marks = {}
        for subject in subjects:
            marks[subject] = int(input(f"Enter marks for {subject}: "))

        student = {
            "id": student_id,
            "name": name,
            "marks": marks
        }

        self.students.append(student)
        self.student_ids.add(student_id)

        print("Student added successfully!")

    # -------------------------------
    # Marks Calculation Module
    # -------------------------------
    def calculate_total_percentage(self, student):
        total = sum(student["marks"].values())
        percentage = total / len(subjects)
        return total, percentage

    # -------------------------------
    # Grade System Module
    # -------------------------------
    def calculate_grade(self, percentage):
        if percentage >= 90:
            return "A+"
        elif percentage >= 75:
            return "A"
        elif percentage >= 60:
            return "B"
        elif percentage >= 40:
            return "C"
        else:
            return "Fail"

    # -------------------------------
    # Rank Generator Module
    # -------------------------------
    def generate_ranks(self):
        self.students.sort(
            key=lambda s: sum(s["marks"].values()),
            reverse=True
        )

        rank = 1
        for student in self.students:
            student["rank"] = rank
            rank += 1

    # -------------------------------
    # Report Generator Module
    # -------------------------------
    def generate_report(self):
        if not self.students:
            print("⚠ No student records found!")
            return

        self.generate_ranks()

        print("\n========== STUDENT RESULT REPORT ==========\n")

        for student in self.students:
            total, percentage = self.calculate_total_percentage(student)
            grade = self.calculate_grade(percentage)

            print(f"Student ID : {student['id']}")
            print(f"Name       : {student['name']}")
            print("Marks:")
            for sub, mark in student["marks"].items():
                print(f"  {sub} : {mark}")

            print(f"Total      : {total}")
            print(f"Percentage : {percentage:.2f}%")
            print(f"Grade      : {grade}")
            print(f"Rank       : {student['rank']}")
            print("-----------------------------------------")


# ==========================
# Main Program (Execution)
# ==========================
system = StudentResultSystem()

while True:
    print("\n===== Student Result System =====")
    print("1. Add Student")
    print("2. Generate Report")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        system.add_student()
    elif choice == "2":
        system.generate_report()
    elif choice == "3":
        print(" Exiting program...")
        break
    else:
        print(" Invalid choice! Try again.")
