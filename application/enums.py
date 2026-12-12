from enum import Enum

class DisplayTasks(Enum):
    ALL = "all"
    NEWEST = "newest"
    PENDING = "pending"
    COMPLETED = "completed"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"