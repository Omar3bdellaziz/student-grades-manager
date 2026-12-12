# filters.py - الفلترة والترتيب
from stats import student_average


def passed_students(students, pass_mark=50):
    return list(filter(lambda name: student_average(students, name) >= pass_mark, students))


def failed_students(students, pass_mark=50):
    return list(filter(lambda name: student_average(students, name) < pass_mark, students))


def ranked_students(students):
    return sorted(students, key=lambda name: student_average(students, name), reverse=True)



def top_student(students):
    if len(students) == 0:
        return None
    return ranked_students(students)[0]
