from enum import Enum

class TaskStatus(Enum):
    PENDING = "pending"
    COMPLETED = "completed"


class TaskPriority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

counter = 1
print("PRIORITY")
for priority in TaskPriority:
    print(f"{counter}. {priority.value.capitalize()}")
    counter += 1


try:
    prio = int(input("\nEnter the priority of the new task: "))
except ValueError:
    print("The value has to be an integer number")
else:
    if prio not in (1, 2, 3):
        print("not in")
    else:
        match prio:
            case 1:
                prio = TaskPriority.LOW
            case 2:
                prio = TaskPriority.MEDIUM
            case 3:
                prio = TaskPriority.HIGH
            case _:
                raise ValueError("Invalid input")

        print(prio)