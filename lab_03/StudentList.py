class StudentList:
    def __init__(self):
        # list of Student objects, sorted by name
        self.students = []

    def printAll(self):
        for student in self.students:
            student.printInfo()

    def addStudent(self, newStudent):
        # find insert position
        insertPosition = 0
        for student in self.students:
            if newStudent.name > student.name:
                insertPosition += 1
            else:
                break
        self.students.insert(insertPosition, newStudent)

    def findStudent(self, name):
        for student in self.students:
            if name == student.name:
                return student
        return None

    def deleteStudent(self, name):
        student = self.findStudent(name)
        if student == None:
            return False
        self.students.remove(student)
        return True

    def updateStudent(self, name, newStudent):
        # delete old student and add new student to keep the list sorted
        if self.deleteStudent(name) == False:
            return False
        self.addStudent(newStudent)
        return True
