import os
from lab_02 import list, loadFromCsv, saveToCsv, addNewElement, deleteElement, updateElement

def test_addNewElement(monkeypatch):
    list.clear()
    list.append({"name": "Bob", "phone": "111", "email": "bob@gmail.com", "group": "KB-232"})
    list.append({"name": "Jon", "phone": "222", "email": "jon@gmail.com", "group": "KB-231"})
    inputs = iter(["Emma", "333", "emma@gmail.com", "KB-232"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(inputs))

    addNewElement()
    assert len(list) == 3
    assert list[1] == {"name": "Emma", "phone": "333", "email": "emma@gmail.com", "group": "KB-232"}

def test_deleteElement(monkeypatch):
    list.clear()
    list.append({"name": "Bob", "phone": "111", "email": "bob@gmail.com", "group": "KB-232"})
    list.append({"name": "Jon", "phone": "222", "email": "jon@gmail.com", "group": "KB-231"})

    monkeypatch.setattr("builtins.input", lambda prompt: "Bob")
    deleteElement()
    assert len(list) == 1
    assert list[0]["name"] == "Jon"

    monkeypatch.setattr("builtins.input", lambda prompt: "Max")
    deleteElement()
    assert len(list) == 1

def test_updateElement(monkeypatch):
    list.clear()
    list.append({"name": "Bob", "phone": "111", "email": "bob@gmail.com", "group": "KB-232"})
    list.append({"name": "Jon", "phone": "222", "email": "jon@gmail.com", "group": "KB-231"})
    inputs = iter(["Bob", "Yan", "555", "", ""])
    monkeypatch.setattr("builtins.input", lambda prompt: next(inputs))

    updateElement()
    assert len(list) == 2
    assert list[0]["name"] == "Jon"
    assert list[1] == {"name": "Yan", "phone": "555", "email": "bob@gmail.com", "group": "KB-232"}

    monkeypatch.setattr("builtins.input", lambda prompt: "Max")
    updateElement()
    assert len(list) == 2

def test_saveToCsv_loadFromCsv():
    list.clear()
    list.append({"name": "Bob", "phone": "111", "email": "bob@gmail.com", "group": "KB-232"})
    list.append({"name": "Jon", "phone": "222", "email": "jon@gmail.com", "group": "KB-231"})

    saveToCsv("test_lab_02.csv")
    list.clear()
    loadFromCsv("test_lab_02.csv")
    os.remove("test_lab_02.csv")
    assert len(list) == 2
    assert list[0] == {"name": "Bob", "phone": "111", "email": "bob@gmail.com", "group": "KB-232"}
    assert list[1] == {"name": "Jon", "phone": "222", "email": "jon@gmail.com", "group": "KB-231"}
