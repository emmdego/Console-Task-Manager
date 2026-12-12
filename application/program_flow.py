from ..presentation.input_handler import input_handler
from ..presentation.menus import initial_menu, program_menu
from task_services import TaskServices
from infrastructure.task_data_manager import TaskDataManager, TASKS_DATA




def start_program():
    while True:
        initial_menu.initial_menu()
        decision = input_handler()


        match decision:
            case 1:
                run_program()
            case 2:
                break
            case _:
                print("Invalid option")


def run_program():
    services = TaskServices(TaskDataManager(TASKS_DATA))

    program_menu.program_menu()
    decision = input_handler()

    match decision:
        case 1:
            services.create_task