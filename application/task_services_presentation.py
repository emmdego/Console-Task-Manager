from abc import ABC, abstractmethod

class TaskServicesPresentation(ABC):
    @abstractmethod
    def display_tasks(self):
        pass

    @abstractmethod
    def create_task(self):
        pass

    @abstractmethod
    def edit_task_name(self):
        pass    

    @abstractmethod
    def delete_task(self):
        pass

    @abstractmethod
    def change_task_status(self):
        pass

    @abstractmethod
    def change_task_priority(self):
        pass
