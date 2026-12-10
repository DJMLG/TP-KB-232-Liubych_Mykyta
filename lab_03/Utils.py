import csv
from Student import Student

class Utils:
    def __init__(self, fileName):
        self.fileName = fileName

    def loadFromCsv(self, studentList):
        with open(self.fileName, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                studentList.addStudent(Student(row["name"], row["phone"], row["email"], row["group"]))
        print("Data has been loaded from " + self.fileName)

    def saveToCsv(self, studentList):
        with open(self.fileName, "w", newline="") as file:
            fieldnames = ["name", "phone", "email", "group"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for student in studentList.students:
                writer.writerow({"name": student.name, "phone": student.phone, "email": student.email, "group": student.group})
        print("Data has been saved to " + self.fileName)
