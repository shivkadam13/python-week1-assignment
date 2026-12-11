# Student Management System

## Objective

Build a console-based application to manage student records through a clear menu-driven interface. The project demonstrates object-oriented programming, CRUD operations, input validation, and JSON file persistence.

## Features

- Add a student with ID, name, age, course, and marks.
- View all records in a formatted table.
- Search by student ID or full/partial name.
- Update one or more student fields.
- Delete a record only after confirmation.
- Sort records by name or marks.
- Calculate average marks and display the top-performing student.
- Save records automatically and reload them at the next start.
- Handle invalid menu choices, duplicate IDs, missing fields, and invalid numerical input.

## Technologies Used

- Python 3
- Object-oriented programming (classes)
- JSON file handling
- Exception handling and input validation

## Folder Structure

```text
student_management_system/
|-- main.py                # Menu and program flow
|-- models.py              # Student and StudentManager classes
|-- utils.py               # Input validation and output formatting
|-- README.md
`-- student_records.json   # Created automatically after adding a record
```

## How to Run

1. Open a terminal in this folder.
2. Run the following command:

```powershell
python main.py
```

No external packages are required.

## Sample Input and Output

```text
Enter your choice: 1
Student ID: S101
Name: Ravi Kumar
Age: 20
Course: Python
Marks (0-100): 88
Student added successfully.

Enter your choice: 6
Enter your choice: 3
Average marks: 88.00
```

## Author

Shivraj Kadam
