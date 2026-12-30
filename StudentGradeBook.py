grades = {
    "Amina": 88,
    "Rafi": 95,
    "Nusrat": 76,
    "Tariq": 91,
    "Zoya": 84
}
total = 0
for name in grades:
    total += grades[name]
average = total / len(grades)
print("Class average:", average)
top_name = ""
top_score = 0
for name in grades:
    if grades[name] > top_score:
        top_name = name
        top_score = grades[name]
print("Highest scorer:", top_name, "with", top_score)
search_name = input("Enter a student name: ")
print(grades.get(search_name, "Not found"))
