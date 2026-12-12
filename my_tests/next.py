from enum import Enum

class TaskStatus(Enum):
    PENDING = "pending"
    COMPLETED = "completed"

class TaskPriority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Task:
    def __init__(self, id, name, status=TaskStatus, priority=TaskPriority):
        self.__id = id
        self.__name = name
        self.__status = status
        self.__priority = priority

    def __repr__(self):
        return f"Task(id = {self.__id}, name = '{self.__name}', status = '{self.__status.value}', priority = '{self.__priority.value}')"

    @property
    def id(self):
        return self.__id

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, new_name):
        self.__name = new_name

    @property
    def status(self):
        return self.__status

    @property
    def priority(self):
        return self.__priority


tasks = [Task(1, "a", TaskStatus.PENDING, TaskPriority.HIGH), Task(2, "z", TaskStatus.COMPLETED, TaskPriority.LOW), Task(3, "j", TaskStatus.PENDING, TaskPriority.MEDIUM)]


id_test = next((t for t in tasks if t.id == 4), None) # The "next" function stops the loop when it finds the id, it also doesn't reserve space in memory, and we can give it a value if it doesn't find the id
print(id_test)


id_t2 = [t for t in tasks if t.id == 4] # In this case the list comprehension reserve space in memory, go through the entire list even if it has already found it, and if the id doesn't exist, it'll return an empty list
print(id_t2)


if next((t for t in tasks if t.id == 3), None):
    print("task found")
else:
    print("task not found")


if next((t for t in tasks if t.id == 4), None):
    print(f"task found: {t}")
else:
    print("task not found")


task = next((t for t in tasks if t.id == 3), None)
if task:
    print(tasks[2])
    print(task)

    task.name = "jhon z"

    print(tasks[2])
    print(task)

    del tasks[tasks.index(task)]

    print(tasks)
    print(task)
else:
    print("error")