"""Data classes and file persistence for the Student Management System."""

import json
from pathlib import Path


DATA_FILE = Path(__file__).with_name("student_records.json")


class Student:
    def __init__(self, student_id, name, age, course, marks):
        self.student_id = str(student_id)
        self.name = name
        self.age = int(age)
        self.course = course
        self.marks = float(marks)

    def to_dict(self):
        return {"student_id": self.student_id, "name": self.name, "age": self.age,
                "course": self.course, "marks": self.marks}

    @classmethod
    def from_dict(cls, record):
        return cls(record["student_id"], record["name"], record["age"],
                   record["course"], record["marks"])


class StudentManager:
    def __init__(self):
        self.students = []
        self.load_records()

    def load_records(self):
        if not DATA_FILE.exists():
            return
        try:
            with DATA_FILE.open("r", encoding="utf-8") as file:
                self.students = [Student.from_dict(item) for item in json.load(file)]
        except (OSError, ValueError, KeyError):
            print("Saved records could not be loaded. Starting with an empty list.")
            self.students = []

    def save_records(self):
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump([student.to_dict() for student in self.students], file, indent=4)

    def find_by_id(self, student_id):
        return next((student for student in self.students
                     if student.student_id == str(student_id).strip()), None)

    def add(self, student):
        if self.find_by_id(student.student_id):
            return False, "A student with this ID already exists."
        self.students.append(student)
        self.save_records()
        return True, "Student added successfully."

    def search(self, keyword):
        keyword = keyword.strip().lower()
        return [student for student in self.students
                if student.student_id.lower() == keyword or keyword in student.name.lower()]

    def update(self, student_id, name=None, age=None, course=None, marks=None):
        student = self.find_by_id(student_id)
        if not student:
            return False, "Student ID not found."
        if name is not None:
            student.name = name
        if age is not None:
            student.age = age
        if course is not None:
            student.course = course
        if marks is not None:
            student.marks = marks
        self.save_records()
        return True, "Student details updated successfully."

    def delete(self, student_id):
        student = self.find_by_id(student_id)
        if not student:
            return False, "Student ID not found."
        self.students.remove(student)
        self.save_records()
        return True, "Student record deleted successfully."

    def average_marks(self):
        return sum(student.marks for student in self.students) / len(self.students) if self.students else None

    def top_student(self):
        return max(self.students, key=lambda student: student.marks) if self.students else None
