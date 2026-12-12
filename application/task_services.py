from .enums import DisplayTasks
from ..domain.enums import TaskStatus, TaskPriority
from ..domain.task import Task
from ..domain.task_services_template import TaskServicesTemplate

class TaskServices(TaskServicesTemplate):
    def __init__(self, repository):
        super().__init__(repository)

    def display_tasks(self, option: DisplayTasks):
        match option.value:
            case "all":
                return self.__repository.__tasks
            case "newest":
                return self.__repository.__tasks.reverse()
            case "pending":
                return [t for t in self.__repository.__tasks if t.status.value == "pending"]
            case "completed":
                return [t for t in self.__repository.__tasks if t.status.value == "completed"]
            case "low":
                return [t for t in self.__repository.__tasks if t.priority.value == "low"]
            case "medium":
                return [t for t in self.__repository.__tasks if t.priority.value == "medium"]
            case "high":
                return [t for t in self.__repository.__tasks if t.priority.value == "high"]


    def __verify_id(self, task_id):
        return next((t for t in self.__repository.__tasks if t == task_id), None)

    def __assign_id(self):
        self.__repository.__tasks[-1].id = self.__repository.__next_id
        self.__repository.__next_id += 1


    def create_task(self, name, priority: TaskPriority):
        if not name.strip():
            raise ValueError("The name can't be empty")
        
        if not isinstance(priority, TaskPriority):
            raise ValueError("Invalid priority type")

        self.__repository.__tasks.append(Task(name, TaskStatus.PENDING, TaskPriority(priority)))
        self.__assign_id()

        print("Success\n")
        

    def edit_task_name(self, task_id, new_name):
        if not new_name.strip():
            raise ValueError("The name can't be empty")

        task = self.__verify_id(task_id)
        if task:
            self.__repository.__tasks[self.__repository.__tasks.index(task)].name = new_name
        else:
            raise ValueError("The task for the given id doesn't exist")
        

    def delete_task(self, task_id):
        task = self.__verify_id(task_id)
        if task:
            del self.__repository.__tasks[self.__repository.__tasks.index(task)]
        else:
            raise ValueError("The task for the given id doesn't exist")


    def change_task_status(self, task_id):
        task = self.__verify_id(task_id)
        if task:
            if task.status.value == "pending":
                self.__repository.__tasks[self.__repository.__tasks.index(task)].status = TaskStatus.COMPLETED
            else:
                self.__repository.__tasks[self.__repository.__tasks.index(task)].status = TaskStatus.PENDING
        else:
            raise ValueError("The task for the given id doesn't exist")


    def change_task_priority(self, task_id, new_priority: TaskPriority):
        task = self.__verify_id(task_id)
        if task:
            self.__repository.__tasks[self.__repository.__tasks.index(task)].priority = TaskPriority(new_priority)
        else:
            raise ValueError("The task for the given id doesn't exist")    