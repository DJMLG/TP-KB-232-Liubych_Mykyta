student = {"name": "Mykyta", "age": 19}
print("Start dictionary:", student)

student.update({"age": 20, "group": "KB-232"})
print("update():", student)

del student["age"]
print("del student['age']:", student)

print("keys():", student.keys())
print("values():", student.values())
print("items():", student.items())

student.clear()
print("clear():", student)
