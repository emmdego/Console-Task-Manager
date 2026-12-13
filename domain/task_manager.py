from abc import ABC, abstractmethod

class TasksManager(ABC):
    def __init__(self, archive):
        self._archive = archive
        self._tasks = self._load_tasks()
        self._next_id = 1 if len(self._tasks) == 0 else self._tasks[-1].id + 1

    @abstractmethod
    def _load_tasks(self):
        pass

    @abstractmethod
    def save_tasks(self):
        pass
