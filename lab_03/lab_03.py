from sys import argv
from Student import Student
from StudentList import StudentList
from Utils import Utils

def main():
    if len(argv) < 2:
        print("Please specify csv file: python lab_03.py lab_03.csv")
        return
    utils = Utils(argv[1])
    studentList = StudentList()
    utils.loadFromCsv(studentList)
    while True:
        chouse = input("Please specify the action [ C create, U update, D delete, P print,  X exit ] ")
        match chouse:
            case "C" | "c":
                print("New element will be created:")
                name = input("Pease enter student name: ")
                phone = input("Please enter student phone: ")
                email = input("Please enter student email: ")
                group = input("Please enter student group: ")
                studentList.addStudent(Student(name, phone, email, group))
                print("New element has been added")
                studentList.printAll()
            case "U" | "u":
                print("Existing element will be updated")
                name = input("Please enter name to be updated: ")
                student = studentList.findStudent(name)
                if student == None:
                    print("Element was not found")
                else:
                    print("Leave the field empty to keep the old value")
                    newName = input("New name [" + student.name + "]: ") or student.name
                    newPhone = input("New phone [" + student.phone + "]: ") or student.phone
                    newEmail = input("New email [" + student.email + "]: ") or student.email
                    newGroup = input("New group [" + student.group + "]: ") or student.group
                    studentList.updateStudent(name, Student(newName, newPhone, newEmail, newGroup))
                    print("Element has been updated")
                studentList.printAll()
            case "D" | "d":
                print("Element will be deleted")
                name = input("Please enter name to be delated: ")
                if studentList.deleteStudent(name):
                    print("Element has been deleted")
                else:
                    print("Element was not found")
            case "P" | "p":
                print("List will be printed")
                studentList.printAll()
            case "X" | "x":
                utils.saveToCsv(studentList)
                print("Exit()")
                break
            case _:
                print("Wrong chouse")


if __name__ == "__main__":
    main()
