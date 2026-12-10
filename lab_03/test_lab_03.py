import os
from Student import Student
from StudentList import StudentList
from Utils import Utils

def test_addStudent():
    studentList = StudentList()
    studentList.addStudent(Student("Jon", "222", "jon@gmail.com", "KB-231"))
    studentList.addStudent(Student("Bob", "111", "bob@gmail.com", "KB-232"))
    studentList.addStudent(Student("Emma", "333", "emma@gmail.com", "KB-232"))
    assert len(studentList.students) == 3
    assert studentList.students[0].name == "Bob"
    assert studentList.students[1].name == "Emma"
    assert studentList.students[2].name == "Jon"

def test_deleteStudent():
    studentList = StudentList()
    studentList.addStudent(Student("Bob", "111", "bob@gmail.com", "KB-232"))
    studentList.addStudent(Student("Jon", "222", "jon@gmail.com", "KB-231"))
    assert studentList.deleteStudent("Bob") == True
    assert len(studentList.students) == 1
    assert studentList.students[0].name == "Jon"
    assert studentList.deleteStudent("Max") == False
    assert len(studentList.students) == 1

def test_updateStudent():
    studentList = StudentList()
    studentList.addStudent(Student("Bob", "111", "bob@gmail.com", "KB-232"))
    studentList.addStudent(Student("Jon", "222", "jon@gmail.com", "KB-231"))
    assert studentList.updateStudent("Bob", Student("Yan", "555", "bob@gmail.com", "KB-232")) == True
    assert len(studentList.students) == 2
    assert studentList.students[0].name == "Jon"
    assert studentList.students[1].name == "Yan"
    assert studentList.students[1].phone == "555"
    assert studentList.updateStudent("Max", Student("Max", "777", "max@gmail.com", "KB-231")) == False
    assert len(studentList.students) == 2

def test_saveToCsv_loadFromCsv():
    studentList = StudentList()
    studentList.addStudent(Student("Bob", "111", "bob@gmail.com", "KB-232"))
    studentList.addStudent(Student("Jon", "222", "jon@gmail.com", "KB-231"))
    utils = Utils("test_lab_03.csv")
    utils.saveToCsv(studentList)

    newList = StudentList()
    utils.loadFromCsv(newList)
    os.remove("test_lab_03.csv")
    assert len(newList.students) == 2
    assert newList.students[0].name == "Bob"
    assert newList.students[0].phone == "111"
    assert newList.students[1].name == "Jon"
    assert newList.students[1].group == "KB-231"
