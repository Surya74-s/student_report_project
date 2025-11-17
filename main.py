from data import students
from calculator import get_student_summary, get_top_student

def print_report():
    print("=== Student Marks Report ===")
    print()

    summary = get_student_summary(students)
    for s in summary:
        print(f"Student: {s['name']}, Average Marks: {s['average']}")

    print()
    top = get_top_student(students)
    print(f"Top student: {top['name']} with total marks {sum(top['marks'])}")

if __name__ == "__main__":
    print_report()
