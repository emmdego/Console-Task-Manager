from abc import ABC, abstractmethod

class TaskServicesTemplate(ABC):
    def __init__(self, repository):
        self.__repository = repository

    @abstractmethod
    def display_tasks(self, option):
        pass

    @abstractmethod
    def __verify_id(self, task_id):
        pass

    @abstractmethod
    def __assign_id(self):
        pass

    @abstractmethod
    def create_task(self, name, priority):
        pass

    @abstractmethod
    def edit_task_name(self, task_id, new_name):
        pass

    @abstractmethod
    def delete_task(self, task_id):
        pass

    @abstractmethod
    def change_task_status(self, task_id):
        pass

    @abstractmethod
    def change_task_priority(self, task_id, new_priority):
        pass