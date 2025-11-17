def average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

def get_student_summary(students):
    summary = []
    for student in students:
        avg = average(student["marks"])
        summary.append({
            "name": student["name"],
            "average": round(avg, 2)
        })
    return summary

def get_top_student(students):
    if not students:
        return None
    return max(students, key=lambda s: sum(s["marks"]))
