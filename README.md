# Console-based Task Manager

This project was made for organizing tasks in the console, with a JSON as a 'database', and primarily to create the 'first-system' of mine and show what I've learned so far in programming logic, business logic, python, OOP and SOLID

## Features

The system is capable of:
- Create tasks
- Display tasks(filter by all, newest, status and priority)
- Edit the name of the tasks
- Delete tasks
- Change the tasks status(pending/completed)
- Change the tasks priority(low/medium/high)
- Save current tasks into a JSON file
- Load tasks from a JSON file

## Requirements

- **Python:** 3.10 or higher (Tested on Python 3.13.5)
- **Dependencies:** None (The system only use the standar library from Python)
- **Operating system:** Multiplatform

## Installation and Execution

### Installation

1. Navigate to the folder where we want to clone the system:
```bash
cd Documents
```

2. Clone the repository and enter the repository:
```bash
git clone https://github.com/emmdego/Console-Task-Manager.git
cd Console-Task-Manager
```

### Execution
- **Windows:**
```bash
python main.py
```

- **Linux:**
```bash
python3 main.py
```

- **MacOS:**
```bash
python3 main.py
```

## Usage Examples
1. Initial menu:

<p align="center">
    <img src="assets/initial_menu.png" alt="Initial menu to enter the system">
</p>

2. System principal menu:

<p align="center">
    <img src="assets/system_principal_menu.png" alt="Principal menu of the system">
</p>

3. Show tasks(different filters for the display of tasks):

<p align="center">
    <img src="assets/show_tasks.png">
</p>

## Project Structure
```text
Console-Task-Manager/
├── application/
│   ├── enums.py
│   ├── __init__.py
│   ├── program_flow.py
│   ├── task_services_presentation.py
│   └── task_services.py
├── assets/
│   ├── initial_menu.png
│   ├── show_tasks.png
│   └── system_principal_menu.png
├── domain/
│   ├── enums.py
│   ├── __init__.py
│   ├── task_manager.py
│   ├── task.py
│   └── task_services_template.py
├── infrastructure/
│   ├── __init__.py
│   └── task_data_manager.py
├── my_tests/
│   ├── json/
│   │   ├── characters.json
│   │   ├── json_dump.py
│   │   ├── json_full_workflow.py
│   │   ├── json_load.py
│   │   ├── json_tests.py
│   │   ├── people.json
│   │   └── products.json
│   ├── a.py
│   ├── b.py
│   ├── classes_&_dicts.py
│   ├── c.py
│   ├── d.py
│   ├── enum_tests.py
│   ├── e.py
│   ├── f.py
│   ├── g.py
│   ├── __init__.py
│   ├── list_with_classes.py
│   ├── next.py
│   └── validation_decorators.py
├── presentation/
│   ├── menus/
│   │   ├── initial_menu.py
│   │   └── program_menu.py
│   ├── __init__.py
│   ├── input_handler.py
│   └── services_presentation.py
├── main.py
└── README.md

9 directories, 42 files
```

## Technical decisions

### Explanation of the architecture
I used a **Clean Architecture** based on 4 layers(Domain, Application, Infrastructure and Presentation) principally, because it's the architecture I've practiced the most, so I wanted to use it for my first "made by hand" system, and also, I think it's appropiate for this project of a console-based task manager

### Explanation of the data saving
For this project, I chose **JSON files** to be the ones saving the information of the user, principally, because I wanted to practice how to manipulate JSON (load and save) from native python

### Explanation of [my_tests](my_tests/) folder
I used this folder for tests before implementing something I didn't know, for example, testing the JSON files in python, some specific rules of Enums, etc.

## License
This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for more details


## Author

**Emmanuel Escudero Arango** -- *Software Analyst and Developer / SENA apprentice*

**GitHub:** [@emmdego](https://github.com/emmdego)

**LinkedIn:** [Emmanuel](https://www.linkedin.com/in/emmanuel-escudero/)

**Correo:** escuderoarangoemmanuel@gmail.com
