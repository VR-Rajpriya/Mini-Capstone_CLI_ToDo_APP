# CLI To-Do Application

A simple command-line to-do app built with Python that manages tasks persistently using JSON storage.

## Features

- Add, list, complete, and delete tasks
- Persistent storage using JSON
- Auto-generated task IDs
- Status tracking (pending/completed)
- Interactive menu-driven interface

## Quick Start

### Prerequisites
- Python 3.7+
- pytest (for testing)

### Installation

```bash
pip install pytest
```

### Run the Application

```bash
python todo.py
```

### Run Tests

```bash
pytest test_todo.py -v
```

## Usage

Menu options:
1. Add Task
2. List Tasks
3. Complete Task
4. Delete Task
5. Exit

## Task Structure

Tasks are stored in `tasks.json`:

```json
[
  {
    "id": 1,
    "description": "Buy groceries",
    "status": "pending"
  }
]
```

## Core Functions

- `add_task(description)` - Add a new task
- `list_tasks()` - Display all tasks
- `complete_task(task_id)` - Mark task as completed
- `delete_task(task_id)` - Remove a task
- `load_tasks()` - Load tasks from file
- `save_tasks()` - Save tasks to file

## Testing

The test suite includes 7 comprehensive tests covering all core functionality:
- Adding, listing, completing, and deleting tasks
- Loading and saving tasks
- Error handling

## Project Files

- `todo.py` - Main application
- `test_todo.py` - Test suite (7 tests in TestTodoApp class)
- `tasks.json` - Task storage (auto-created)
- `README.md` - Documentation

## License

Created as a mini-capstone project for GitHub Copilot Training.
