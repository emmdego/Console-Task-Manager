from application.enums import DisplayTasks
from domain.enums import TaskStatus, TaskPriority
from domain.task import Task
from domain.task_services_template import TaskServicesTemplate

class TaskServices(TaskServicesTemplate):
    def __init__(self, repository):
        super().__init__(repository)

    @property
    def repository(self):
        return self._repository

    def display_tasks(self, option: DisplayTasks):
        match option.value:
            case "all":
                return self._repository._tasks
            case "newest":
                return self._repository._tasks.reverse()
            case "pending":
                return [t for t in self._repository._tasks if t.status.value == "pending"]
            case "completed":
                return [t for t in self._repository._tasks if t.status.value == "completed"]
            case "low":
                return [t for t in self._repository._tasks if t.priority.value == "low"]
            case "medium":
                return [t for t in self._repository._tasks if t.priority.value == "medium"]
            case "high":
                return [t for t in self._repository._tasks if t.priority.value == "high"]


    def _verify_id(self, task_id):
        return next((t for t in self._repository._tasks if t == task_id), None)

    def _assign_id(self):
        self._repository._tasks[-1].id = self._repository._next_id
        self._repository._next_id += 1


    def create_task(self, name, priority: TaskPriority):
        if not name.strip():
            raise ValueError("The name can't be empty")
        
        if not isinstance(priority, TaskPriority):
            raise ValueError("Invalid priority type")

        self._repository._tasks.append(Task(name, TaskStatus.PENDING, TaskPriority(priority)))
        self._assign_id()

        print("Success\n")
        

    def edit_task_name(self, task_id, new_name):
        if not new_name.strip():
            raise ValueError("The name can't be empty")

        task = self._verify_id(task_id)
        if task:
            self._repository._tasks[self._repository._tasks.index(task)].name = new_name
        else:
            raise ValueError("The task for the given id doesn't exist")
        

    def delete_task(self, task_id):
        task = self._verify_id(task_id)
        if task:
            del self._repository._tasks[self._repository._tasks.index(task)]
        else:
            raise ValueError("The task for the given id doesn't exist")


    def change_task_status(self, task_id):
        task = self._verify_id(task_id)
        if task:
            if task.status.value == "pending":
                self._repository._tasks[self._repository._tasks.index(task)].status = TaskStatus.COMPLETED
            else:
                self._repository._tasks[self._repository._tasks.index(task)].status = TaskStatus.PENDING
        else:
            raise ValueError("The task for the given id doesn't exist")


    def change_task_priority(self, task_id, new_priority: TaskPriority):
        task = self._verify_id(task_id)
        if task:
            self._repository._tasks[self._repository._tasks.index(task)].priority = TaskPriority(new_priority)
        else:
            raise ValueError("The task for the given id doesn't exist")    