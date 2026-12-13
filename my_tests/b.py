from enum import Enum

class DisplayTasks(Enum):
    ALL = "all"
    NEWEST = "newest"
    PENDING = "pending"
    COMPLETED = "completed"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


l = list(DisplayTasks)
print(l)
option = l[0].name
print(option)

option2 = list(DisplayTasks)[1]
print(type(option2))