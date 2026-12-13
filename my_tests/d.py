from enum import Enum

class DisplayTasks(Enum):
    ALL = "all"
    NEWEST = "newest"
    PENDING = "pending"
    COMPLETED = "completed"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

counter = 1
for d in DisplayTasks:
    print(f"{counter}. {d}")
    counter += 1

option = int(input("Choose an option: "))

if option not in range(1, 8):
    raise ValueError("Option not in the given range")
else:
    option = list(DisplayTasks)[option - 1]
    print(option)