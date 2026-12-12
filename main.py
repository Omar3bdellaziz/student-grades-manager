# main.py - القايمة الرئيسية
from students import add_student, remove_student, add_grade
from stats import student_average, highest_grade, lowest_grade, class_average
from filters import passed_students, failed_students, ranked_students, top_student
from search import search_student, show_all

MENU = """
===== Student Grades Manager =====
1. Add student
2. Remove student
3. Add grade
4. Show all students
5. Student stats
6. Class average
7. Passed students
8. Failed students
9. Ranking
10. Search
11. Top student
0. Exit
"""


def read_grade():
    try:
        return float(input("Grade: "))
    except ValueError:
        return -1


def main():
    students = {}
    while True:
        print(MENU)
        choice = input("Choose: ").strip()

        if choice == "1":
            print(add_student(students, input("Name: ").strip()))
        elif choice == "2":
            print(remove_student(students, input("Name: ").strip()))
        elif choice == "3":
            name = input("Name: ").strip()
            print(add_grade(students, name, read_grade()))
        elif choice == "4":
            print(show_all(students))
        elif choice == "5":
            name = input("Name: ").strip()
            if name in students:
                print("Average:", student_average(students, name))
                print("Highest:", highest_grade(students, name))
                print("Lowest:", lowest_grade(students, name))
            else:
                print("Student not found.")
        elif choice == "6":
            print("Class average:", round(class_average(students), 1))
        elif choice == "7":
            print("Passed:", passed_students(students))
        elif choice == "8":
            print("Failed:", failed_students(students))
        elif choice == "9":
            for i, name in enumerate(ranked_students(students), start=1):
                print(i, name, round(student_average(students, name), 1))
        elif choice == "10":
            print(search_student(students, input("Search: ")))
        elif choice == "11":
            print("Top student:", top_student(students))
        elif choice == "0":
            print("Bye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
