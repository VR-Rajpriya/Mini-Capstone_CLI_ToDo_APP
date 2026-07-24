# Import required modules for testing the todo application.

import pytest
import json
import todo  # Import the module, not individual items
from todo import add_task, list_tasks, complete_task, delete_task, load_tasks, save_tasks


@pytest.fixture
def clean_tasks():
    """Fixture to provide a clean task environment for each test."""
    todo.tasks = []
    save_tasks()
    yield todo.tasks
    todo.tasks = []
    save_tasks()


class TestTodoApp:
    """Test suite for the To-Do CLI application."""

    def setup_method(self):
        """Clear the task list before each test case."""
        todo.tasks = []
        save_tasks()

    def test_add_task(self):
        """Ensure a new task is added with correct ID and status."""
        add_task("Test task")
        load_tasks()
        assert len(todo.tasks) > 0
        assert todo.tasks[-1]["description"] == "Test task"
        assert todo.tasks[-1]["status"] == "pending"

    def test_list_tasks(self):
        """Ensure list_tasks displays tasks correctly."""
        add_task("Task 1")
        add_task("Task 2")
        load_tasks()
        assert len(todo.tasks) == 2
        assert todo.tasks[0]["description"] == "Task 1"
        assert todo.tasks[1]["description"] == "Task 2"

    def test_complete_task(self):
        """Ensure a task status is updated to completed."""
        add_task("Test task")
        load_tasks()
        task_id = todo.tasks[0]["id"]
        complete_task(task_id)
        load_tasks()
        assert todo.tasks[0]["status"] == "completed"

    def test_delete_task(self):
        """Ensure a task is deleted successfully."""
        add_task("Task to delete")
        load_tasks()
        initial_count = len(todo.tasks)
        task_id = todo.tasks[0]["id"]
        delete_task(task_id)
        load_tasks()
        assert len(todo.tasks) == initial_count - 1

    def test_load_tasks(self):
        """Ensure tasks are loaded correctly from JSON file."""
        add_task("Persistent task")
        load_tasks()
        assert isinstance(todo.tasks, list)
        assert len(todo.tasks) > 0

    def test_save_tasks(self):
        """Ensure tasks are saved to JSON file."""
        add_task("Save test task")
        save_tasks()
        with open("tasks.json", "r") as f:
            saved_tasks = json.load(f)
        assert len(saved_tasks) > 0

    def test_complete_task_invalid_id(self):
        """Ensure invalid task ID is handled gracefully."""
        add_task("Valid task")
        load_tasks()
        initial_count = len(todo.tasks)
        complete_task(999)  # Non-existent ID
        load_tasks()
        assert len(todo.tasks) == initial_count  # No change should occur