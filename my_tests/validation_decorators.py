from functools import wraps
from enum import Enum

class TaskStatus(Enum):
    PENDING = "pending"
    COMPLETED = "completed"


class TaskPriority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


def error_catcher(func):
    @wraps(func)
    def wrapper(self, *args, **kwargs):
        try:
            return func(self, *args, **kwargs)
        except ValueError as e:
            print(f"Value error: {e}")
    return wrapper


class Task:
    @error_catcher
    def __init__(self, name, status: TaskStatus, priority: TaskPriority):
        # Verifying the status type
        if not isinstance(status, TaskStatus):
            raise ValueError("Invalid status type")

        # Verifying the priority type
        if not isinstance(priority, TaskPriority):
            raise ValueError("Invalid priority type")

        self.__id = None
        self.__name = name
        self.__status = status
        self.__priority = priority

    
    # String for the object
    def __str__(self):
        return f'{self.__name}'

    # Representation for the object
    def __repr__(self):
        return f"Task(id={self.__id}, name='{self.__name}', status='{self.__status.value}', priority='{self.__priority.value}')"

    

    # Getter and setter for the id
    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, new_id):
        self.__id = new_id
    

    # Getter and setter for the name
    @property
    def name(self):
        return self.__name

    @name.setter
    @error_catcher
    def name(self, new_name):
        if new_name == self.name:
            raise ValueError("The new name is the same as the current name")
        self.__name = new_name


    # Getter for the status
    @property
    def status(self):
        return self.__status


    # Getter and setter for the priority
    @property
    def priority(self):
        return self.__priority

    @priority.setter
    @error_catcher
    def priority(self, new_priority: TaskPriority):
        if not isinstance(new_priority, TaskPriority):
            raise ValueError("Invalid priority type")

        if new_priority == self.__priority:
            raise ValueError("The new priority is the same as the current priority")
        
        self.__priority = new_priority


task = Task("a", TaskStatus.COMPLETED, "a")

print("message after error")

task = Task("a", TaskStatus.COMPLETED, TaskPriority.MEDIUM)

task.name = "a"