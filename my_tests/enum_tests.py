# Testing if enums can be iterable with the for loop

from enum import Enum

class ExampleEnum(Enum):
    OPTION1 = "option1"
    OPTION2 = "option2"
    OPTION3 = "option3"
    OPTION4 = "option4"
    OPTION6 = "option6"


counter = 1
for enum in ExampleEnum:
    print(f"{counter}. {enum.value}")
    counter += 1