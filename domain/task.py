from .enums import TaskStatus, TaskPriority

class Task:
    def __init__(self, name, status: TaskStatus, priority: TaskPriority):
        # Verifying the status type
        if not isinstance(status, TaskStatus):
            raise ValueError("Invalid status type")

        # Verifying the priority type
        if not isinstance(priority, TaskPriority):
            raise ValueError("Invalid priority type")

        self.__name = name
        self.__status = status
        self.__priority = priority

    
    # String for the object
    def __str__(self):
        return f'{self.__name}'


    # Getter and setter for the name
    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, new_name):
        if new_name == self.__name:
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
    def priority(self, new_priority: TaskPriority):
        if not isinstance(new_priority, TaskPriority):
            raise ValueError("Invalid priority type")

        if new_priority == self.__priority:
            raise ValueError("The new priority is the same as the current priority")
        
        self.__priority = new_priority
    
