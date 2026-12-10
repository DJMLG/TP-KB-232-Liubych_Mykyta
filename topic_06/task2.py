students = [
    {"name": "Kate", "mark": 90},
    {"name": "Bob", "mark": 75},
    {"name": "Mike", "mark": 82},
    {"name": "Ann", "mark": 95}
]

print("Sorted by name:")
for student in sorted(students, key=lambda student: student["name"]):
    print(student["name"], student["mark"])

print("Sorted by mark:")
for student in sorted(students, key=lambda student: student["mark"]):
    print(student["name"], student["mark"])
