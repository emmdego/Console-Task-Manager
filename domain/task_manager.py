from abc import ABC, abstractmethod

class TasksManager(ABC):
    def __init__(self, archive):
        self.__archive = archive
        self.__tasks = self.__load_tasks()
        self.__next_id = 1 if len(self.__tasks) == 0 else self.__tasks[-1].id + 1

    @abstractmethod
    def __load_tasks(self):
        pass

    @abstractmethod
    def save_tasks(self):
        pass

    @abstractmethod
    def __assign_id(self):
        pass

    @abstractmethod
    def create_task(self):
        pass

    @abstractmethod
    def edit_task(self):
        pass

    @abstractmethod
    def delete_task(self):
        pass

    @abstractmethod
    def display_tasks(self):
        pass

    @abstractmethod
    def change_task_status(self):
        pass