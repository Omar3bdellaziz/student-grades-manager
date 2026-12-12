# stats.py - الإحصائيات


def calculate_average(*grades):
    if len(grades) == 0:
        return 0
    return sum(grades) / len(grades)


def student_average(students, name):
    return calculate_average(*students[name])


def highest_grade(students, name):
    return max(students[name]) if students[name] else None


def lowest_grade(students, name):
    return min(students[name]) if students[name] else None


def class_average(students):
    if not students:
        return 0
    averages = list(map(lambda name: student_average(students, name), students))
    return sum(averages) / len(averages)
