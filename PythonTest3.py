grade = {"alice" : 88, "bob" : 95, "Charlie": 72,"Diana": 91,"Ethan": 65}
total = 0
for score in grade.values():
    total += score
    average = total / len(grade)
print(f"Class Average: {average:.2f}")
top_student = max(grade, key=grade.get)
bottom_student = min(grade, key=grade.get)
print(f"Top Scorer: {top_student} ({grade[top_student]})")
print(f"Bottom Scorer: {bottom_student} ({grade[bottom_student]})")
search_name = input("\nEnter a student's name to look up their grade: ")
student_grade = grade.get(search_name, "Student not found.")
print(f"Result: {student_grade}")