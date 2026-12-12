# search.py - البحث والعرض
from stats import student_average


def search_student(students, text):
    return [name for name in students if text.lower() in name.lower()]


def show_all(students):
    if not students:
        return "No students yet."
    lines = [
        f"{name}: grades={grades}, average={student_average(students, name):.1f}"
        for name, grades in students.items()
    ]
    return "\n".join(lines)
