from domain.enums import TaskStatus, TaskPriority

class Task:
    def __init__(self, name, status: TaskStatus, priority: TaskPriority, id: int | None = None):
        # Verifying the status type
        if not isinstance(status, TaskStatus):
            raise ValueError("Invalid status type")

        # Verifying the priority type
        if not isinstance(priority, TaskPriority):
            raise ValueError("Invalid priority type")

        self.__id = id
        self.__name = name
        self.__status = status
        self.__priority = priority

    
    # String for the object
    def __str__(self):
        return f"Id {self.id}. {self.name}\nStatus: {self.status}\nPriority: {self.priority}\n"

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
    def name(self, new_name):
        if new_name == self.__name:
            raise ValueError("The new name is the same as the current name")
        self.__name = new_name


    # Getter and setter for the status
    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, new_status: TaskStatus):
        if not isinstance(new_status, TaskStatus):
            raise ValueError("Invalid status type")

        if new_status == self.status:
            raise ValueError("The new status is the same as the current status")

        self.__status = new_status


    # Getter and setter for the priority
    @property
    def priority(self):
        return self.__priority

    @priority.setter
    def priority(self, new_priority: TaskPriority):
        if not isinstance(new_priority, TaskPriority):
            raise ValueError("Invalid priority type")

        if new_priority == self.__priority:
            raise ValueError("The new priority is the same as the current priority")
        
        self.__priority = new_priority
    


    # Method to convert the objects into dicts for the JSON
    def to_dict(self):
        return {"id": self.__id, "name": self.__name, "status": self.__status.value, "priority": self.__priority.value}

    # Method to convert the dicts into objects for the lists
    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            id=data["id"],
            name=data["name"],
            status=TaskStatus(data["status"]),
            priority=TaskPriority(data["priority"])
        )