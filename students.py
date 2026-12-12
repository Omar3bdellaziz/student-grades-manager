# students.py - إضافة وحذف الطلاب والدرجات
# شكل الداتا: {"Ahmed": [90, 85], "Sara": [95]}


def add_student(students, name):
    if name in students:
        return f"{name} already exists."
    students[name] = []
    return f"{name} added."


def remove_student(students, name):
    if name not in students:
        return f"{name} not found."
    del students[name]
    return f"{name} removed."


def add_grade(students, name, grade):
    if name not in students:
        return f"{name} not found."
    if grade < 0 or grade > 100:
        return "Grade must be between 0 and 100."
    students[name].append(grade)
    return f"Grade {grade} added to {name}."
