import json
from pathlib import Path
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

    @property
    def id(self):
        return self.__id

    def to_dict(self):
        return {"id": self.__id, "name": self.__name, "status": self.__status.value, "priority": self.__priority.value}


    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            id=data["id"],
            name=data["name"],
            status=TaskStatus(data["status"]),
            priority=TaskPriority(data["priority"])
        )


tasks = [Task(1, "a", TaskStatus.PENDING, TaskPriority.HIGH), Task(2, "z", TaskStatus.COMPLETED, TaskPriority.LOW), Task(3, "j", TaskStatus.PENDING, TaskPriority.MEDIUM)]


for task in tasks:
    print(vars(task))

data_for_json = [task.to_dict() for task in tasks]

print(data_for_json)

tasks2 = [Task.from_dict(d) for d in data_for_json]

for a in tasks2:
    print(vars(a))

print(tasks2[1].id)

