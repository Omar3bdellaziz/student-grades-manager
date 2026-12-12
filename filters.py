# filters.py - الفلترة والترتيب
from stats import student_average


def passed_students(students, pass_mark=50):
    return list(filter(lambda name: student_average(students, name) >= pass_mark, students))


def failed_students(students, pass_mark=50):
    return list(filter(lambda name: student_average(students, name) < pass_mark, students))


def ranked_students(students):
    return sorted(students, key=lambda name: student_average(students, name), reverse=True)
