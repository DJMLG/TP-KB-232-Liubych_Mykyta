class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

students = [
    Student("Kate", 20),
    Student("Bob", 22),
    Student("Mike", 19),
    Student("Ann", 21)
]

print("Sorted by name:")
for student in sorted(students, key=lambda student: student.name):
    print(student.name, student.age)

print("Sorted by age:")
for student in sorted(students, key=lambda student: student.age):
    print(student.name, student.age)
