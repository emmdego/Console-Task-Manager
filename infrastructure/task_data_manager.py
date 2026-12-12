from ..domain.task_manager import TasksManager
import json
from ..domain.task import Task
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

TASKS_DATA = BASE_DIR / "tasks.json"


class TaskDataManager(TasksManager):
    def __init__(self, archive):
        super().__init__(archive)

    def __load_tasks(self):
        try:
            with open(self.__archive, "r", encoding="utf-8") as archive:
                raw_data = json.dump(archive)
        except (FileNotFoundError, json.decoder.JSONDecodeError):
            raw_data = []
        finally:
            return [Task.from_dict(d) for d in raw_data]


    def save_tasks(self):
        data_for_json = [o.to_dict() for o in self.__tasks]
        with open(TASKS_DATA, "w", encoding="utf-8") as archive:
            json.dump(
                [d for d in data_for_json], archive, ensure_ascii=False, indent=4
            )

        print("Success\n")

