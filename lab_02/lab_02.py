import csv
from sys import argv

## List [Item1, Item2, Item3]
## Item {"name":"Jon", "phone":"0631234567", "email":"jon@gmail.com", "group":"KB-231"}

# list is loaded from csv file
list = []

def loadFromCsv(fileName):
    with open(fileName, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            list.append({"name": row["name"], "phone": row["phone"], "email": row["email"], "group": row["group"]})
    print("Data has been loaded from " + fileName)
    return

def saveToCsv(fileName):
    with open(fileName, "w", newline="") as file:
        fieldnames = ["name", "phone", "email", "group"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for item in list:
            writer.writerow(item)
    print("Data has been saved to " + fileName)
    return

def printAllList():
    for elem in list:
        strForPrint = "Student name is " + elem["name"] + ",  Phone is " + elem["phone"] + ",  Email is " + elem["email"] + ",  Group is " + elem["group"]
        print(strForPrint)
    return

def addNewElement():
    name = input("Pease enter student name: ")
    phone = input("Please enter student phone: ")
    email = input("Please enter student email: ")
    group = input("Please enter student group: ")
    newItem = {"name": name, "phone": phone, "email": email, "group": group}
    # find insert position
    insertPosition = 0
    for item in list:
        if name > item["name"]:
            insertPosition += 1
        else:
            break
    list.insert(insertPosition, newItem)
    print("New element has been added")
    return

def deleteElement():
    name = input("Please enter name to be delated: ")
    deletePosition = -1
    for item in list:
        if name == item["name"]:
            deletePosition = list.index(item)
            break
    if deletePosition == -1:
        print("Element was not found")
    else:
        print("Dele position " + str(deletePosition))
        # list.pop(deletePosition)
        del list[deletePosition]
    return


def updateElement():
    name = input("Please enter name to be updated: ")
    updatePosition = -1
    for item in list:
        if name == item["name"]:
            updatePosition = list.index(item)
            break
    if updatePosition == -1:
        print("Element was not found")
        return
    oldItem = list[updatePosition]
    print("Leave the field empty to keep the old value")
    newName = input("New name [" + oldItem["name"] + "]: ") or oldItem["name"]
    newPhone = input("New phone [" + oldItem["phone"] + "]: ") or oldItem["phone"]
    newEmail = input("New email [" + oldItem["email"] + "]: ") or oldItem["email"]
    newGroup = input("New group [" + oldItem["group"] + "]: ") or oldItem["group"]
    newItem = {"name": newName, "phone": newPhone, "email": newEmail, "group": newGroup}
    # delete old element and insert new element to keep the list sorted
    del list[updatePosition]
    insertPosition = 0
    for item in list:
        if newName > item["name"]:
            insertPosition += 1
        else:
            break
    list.insert(insertPosition, newItem)
    print("Element has been updated")
    return

def main():
    if len(argv) < 2:
        print("Please specify csv file: python lab_02.py lab_02.csv")
        return
    fileName = argv[1]
    loadFromCsv(fileName)
    while True:
        chouse = input("Please specify the action [ C create, U update, D delete, P print,  X exit ] ")
        match chouse:
            case "C" | "c":
                print("New element will be created:")
                addNewElement()
                printAllList()
            case "U" | "u":
                print("Existing element will be updated")
                updateElement()
                printAllList()
            case "D" | "d":
                print("Element will be deleted")
                deleteElement()
            case "P" | "p":
                print("List will be printed")
                printAllList()
            case "X" | "x":
                saveToCsv(fileName)
                print("Exit()")
                break
            case _:
                print("Wrong chouse")


if __name__ == "__main__":
    main()
