"""Menu-driven Student Management System."""

from models import Student, StudentManager
from utils import integer, marks, non_empty, show_students


def main():
    manager = StudentManager()
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student\n2. View Students\n3. Search Student\n4. Update Student")
        print("5. Delete Student\n6. Reports and Sorting\n7. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            student = Student(non_empty("Student ID: "), non_empty("Name: "),
                              integer("Age: "), non_empty("Course: "), marks("Marks (0-100): "))
            print(manager.add(student)[1])
        elif choice == "2":
            show_students(manager.students)
        elif choice == "3":
            show_students(manager.search(non_empty("Enter Student ID or name: ")))
        elif choice == "4":
            student_id = non_empty("Enter Student ID to update: ")
            student = manager.find_by_id(student_id)
            if not student:
                print("Student ID not found.")
                continue
            print("Press Enter to keep the current value.")
            name = input(f"Name [{student.name}]: ").strip() or None
            age = integer(f"Age [{student.age}]: ", allow_blank=True)
            course = input(f"Course [{student.course}]: ").strip() or None
            score = marks(f"Marks [{student.marks:.2f}]: ", allow_blank=True)
            print(manager.update(student_id, name, age, course, score)[1])
        elif choice == "5":
            student_id = non_empty("Enter Student ID to delete: ")
            student = manager.find_by_id(student_id)
            if student and input(f"Delete {student.name}? (yes/no): ").strip().lower() in {"yes", "y"}:
                print(manager.delete(student_id)[1])
            elif not student:
                print("Student ID not found.")
            else:
                print("Deletion cancelled.")
        elif choice == "6":
            print("1. Sort by name\n2. Sort by marks\n3. Average marks\n4. Top-performing student")
            report_choice = input("Enter your choice: ").strip()
            if report_choice == "1":
                show_students(sorted(manager.students, key=lambda student: student.name.lower()))
            elif report_choice == "2":
                show_students(sorted(manager.students, key=lambda student: student.marks, reverse=True))
            elif report_choice == "3":
                average = manager.average_marks()
                print("No student records found." if average is None else f"Average marks: {average:.2f}")
            elif report_choice == "4":
                top = manager.top_student()
                show_students([top] if top else [])
            else:
                print("Invalid choice.")
        elif choice == "7":
            print("Records saved. Thank you for using the Student Management System.")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
