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

data_for_json = [o.to_dict() for o in tasks]

for d in data_for_json:
    print(d)


BASE_DIR = Path(__file__).resolve().parent
TASKS_DATA = BASE_DIR / "tasks.json"

with open(TASKS_DATA, "w", encoding="utf-8") as archive:
    json.dump(
        [d for d in data_for_json], archive, indent=4, ensure_ascii=False
    )
