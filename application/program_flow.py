from presentation.input_handler import input_handler
from presentation.menus import initial_menu, program_menu
from presentation.services_presentation import ServicesPresentation
from application.task_services import TaskServices
from infrastructure.task_data_manager import TaskDataManager, TASKS_DATA

def start_program():
    while True:
        try:
            initial_menu.initial_menu()
            try:
                decision = int(input_handler())
            except ValueError:
                print("Error: The value has to be an integer number")
            else:
                match decision:
                    case 1:
                        run_program()
                    case 2:
                        break
                    case _:
                        print("Invalid option")
        except Exception as e:
            print(f"Error: {e}")


def run_program():
    services = TaskServices(TaskDataManager(TASKS_DATA))
    services_presentation = ServicesPresentation()

    while True:
        try:
            program_menu.program_menu()
            try:
                decision = int(input_handler())
            except ValueError:
                print("Error: The value has to be an integer number")
            else:

                match decision:
                    case 1:
                        option = services_presentation.display_tasks()
                        if option:
                            tasks = services.display_tasks(option)
                            if not tasks:
                                print("There are not any tasks yet")
                            else:
                                for t in tasks:
                                    print(t)
                    case 2:
                        name, priority = services_presentation.create_task()
                        services.create_task(name, priority)
                    case 3:
                        task_id, new_name = services_presentation.edit_task_name()
                        services.edit_task_name(task_id, new_name)
                    case 4:
                        task_id = services_presentation.change_task_status()
                        services.change_task_status(task_id)
                    case 5:
                        task_id, priority = services_presentation.change_task_priority()
                        services.change_task_priority(task_id, priority)
                    case 6:
                        task_id = services_presentation.delete_task()
                        if task_id == None:
                            continue
                        else:
                            services.delete_task(task_id)
                    case 7:
                        services.repository.save_tasks()
                    case 8:
                        print("Thanks for using the system!")
                        break
                    case _:
                        print("Choose a valid option")

        except Exception as e:
            print(f"Error: {e}")