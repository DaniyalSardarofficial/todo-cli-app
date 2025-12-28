"""
Integration tests for the add task functionality.

Tests the complete add task workflow from CLI to TaskManager.
"""
import sys
from io import StringIO
from unittest.mock import patch
from src.cli.main import TodoCLI
from src.services.task_manager import TaskManager


class TestAddTaskIntegration:
    """Integration tests for the add task functionality."""
    
    def setup_method(self):
        """Set up a fresh CLI instance for each test."""
        self.cli = TodoCLI()
        # Reset the task manager to start with a clean state
        self.cli.task_manager = TaskManager()
    
    def test_add_task_integration_full_workflow(self):
        """Test the complete workflow of adding a task through CLI to storage."""
        # Simulate command: todo add "Integration Test" "Testing full workflow"
        sys.argv = ["todo", "add", "Integration Test", "Testing full workflow"]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            # Simulate the CLI run with just the add command
            self.cli.handle_add()
        
        output = captured_output.getvalue().strip()
        assert output.startswith("Task added with ID:")
        
        # Verify the task was added to the task manager
        tasks = self.cli.task_manager.get_all_tasks()
        assert len(tasks) == 1
        task = tasks[0]
        
        # Verify task attributes
        assert task.title == "Integration Test"
        assert task.description == "Testing full workflow"
        assert task.completed is False
        
        # Verify the ID was assigned correctly
        task_id = int(output.split()[-1])  # Get the ID from "Task added with ID: {id}"
        assert task.id == task_id
        assert task_id == 1  # First task should get ID 1
    
    def test_multiple_tasks_integration(self):
        """Test adding multiple tasks through CLI."""
        # Add first task
        sys.argv = ["todo", "add", "First Task", "Description for first task"]
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_add()
        
        first_output = captured_output.getvalue().strip()
        first_id = int(first_output.split()[-1])
        assert first_id == 1
        
        # Add second task
        sys.argv = ["todo", "add", "Second Task", "Description for second task"]
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_add()
        
        second_output = captured_output.getvalue().strip()
        second_id = int(second_output.split()[-1])
        assert second_id == 2
        
        # Verify both tasks exist
        tasks = self.cli.task_manager.get_all_tasks()
        assert len(tasks) == 2
        
        task_dict = {task.id: task for task in tasks}
        assert 1 in task_dict
        assert 2 in task_dict
        
        assert task_dict[1].title == "First Task"
        assert task_dict[1].description == "Description for first task"
        
        assert task_dict[2].title == "Second Task"
        assert task_dict[2].description == "Description for second task"
    
    def test_add_task_trimming_integration(self):
        """Test that titles are properly trimmed through the integration."""
        sys.argv = ["todo", "add", "  Trimmed Title  ", "  Description  "]
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_add()
        
        output = captured_output.getvalue().strip()
        assert output.startswith("Task added with ID:")
        
        tasks = self.cli.task_manager.get_all_tasks()
        assert len(tasks) == 1
        task = tasks[0]
        
        # Title should be trimmed but description should remain as provided
        assert task.title == "Trimmed Title"
        assert task.description == "  Description  "  # Description shouldn't be trimmed
    
    def test_add_task_cli_error_handling_integration(self):
        """Test that CLI properly handles errors from TaskManager."""
        # Try to add a task with an empty title (should fail)
        sys.argv = ["todo", "add", "", "Description"]
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_add()
        
        output = captured_output.getvalue().strip()
        assert output == "Error: Task title cannot be empty"
        
        # Verify no task was added
        tasks = self.cli.task_manager.get_all_tasks()
        assert len(tasks) == 0