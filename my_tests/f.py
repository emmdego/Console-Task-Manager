from enum import Enum

class TaskStatus(Enum):
    PENDING = "pending"
    COMPLETED = "completed"


class TaskPriority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

a = TaskPriority.LOW

b = TaskPriority(TaskPriority(a))

print(b)