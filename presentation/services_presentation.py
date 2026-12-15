from application.task_services_presentation import TaskServicesPresentation
from presentation.input_handler import input_handler
from domain.enums import TaskPriority
from application.enums import DisplayTasks

class ServicesPresentation(TaskServicesPresentation):

    def display_tasks(self):
        print("Which tasks do you want to see?")
        counter = 1
        for d in DisplayTasks:
            print(f"{counter}. {d.value}")
            counter += 1

        try:
            option = int(input_handler())
        except ValueError:
            print("Error: The value has to be an integer")
        else:
            if option not in range(1, 8):
                raise ValueError("The value has to be in the given range")
            else:
                return list(DisplayTasks)[option - 1]



    def create_task(self):
        name = input("Enter the name for the new task: ")
        counter = 1
        print("PRIORITY")
        for priority in TaskPriority:
            print(f"{counter}. {priority}")
            counter += 1

        try:
            prio = int(input("\nEnter the priority of the new task: "))
        except ValueError:
            raise ValueError("The value has to be an integer number")
        else:
            if prio not in (1, 2, 3):
                raise ValueError("The value has to be in the given range")
            else:
                return name, list(TaskPriority)[prio - 1]      


    def edit_task_name(self):
        try:
            task_id = int(input("Enter the id of the task: "))   
        except ValueError:
            print("Error: The value has to be an integer number")
        else:
            new_name = input("Enter the new name: ")
            return task_id, new_name



    def delete_task(self):
        try:
            task_id = int(input("Enter the id of the task to delete: "))
        except ValueError:
            print("Error: The value has to be an integer number")
        else:
            try:
                sure = int(input("Are you sure you want to delete the task?\n1. Yes\n2. No\n"))
            except ValueError:
                print("Error: The value has to be an integer number")
            else:
                if sure not in (1, 2):
                    raise ValueError("The value has to be in the given range")
                else:
                    match sure:
                        case 1:
                            return task_id
                        case 2:
                            return None


    def change_task_status(self):
        try:
            task_id = int(input("Enter the id of the task to change status: "))
        except ValueError:
            print("Error: The value has to be an integer number")
        else:
            return task_id


    def change_task_priority(self):
        try:
            task_id = int(input("Enter the id of the task to change priority: "))
        except ValueError:
            print("Error: The value has to be an integer number")
        else:
            counter = 1
            print("PRIORITY")
            for p in TaskPriority:
                print(f"{counter}. {p.value}")
                counter += 1

            try:
                prio = int(input("Enter the number of the new priority for the task: "))
            except ValueError:
                print("Error: The value has to be an integer number")
            else:
                if prio not in (1, 2, 3):
                    raise ValueError("The value has to be in the given range")
                else:
                    return task_id, list(TaskPriority)[prio - 1]