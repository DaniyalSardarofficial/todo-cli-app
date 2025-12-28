"""
Integration tests for the toggle task status functionality.

Tests the complete toggle task status workflow from CLI to TaskManager.
"""
import sys
from io import StringIO
from unittest.mock import patch
from src.cli.main import TodoCLI
from src.services.task_manager import TaskManager


class TestToggleTaskIntegration:
    """Integration tests for the toggle task functionality."""
    
    def setup_method(self):
        """Set up a fresh CLI instance for each test."""
        self.cli = TodoCLI()
        # Reset the task manager to start with a clean state
        self.cli.task_manager = TaskManager()
    
    def test_toggle_task_integration_full_workflow(self):
        """Test the complete workflow of toggling a task status through CLI to TaskManager."""
        # Add a task first
        task_id = self.cli.task_manager.add_task("Test Task", "Test Description")
        
        # Verify it's initially pending
        initial_task = self.cli.task_manager.get_task(task_id)
        assert initial_task.completed is False
        
        # Simulate command: todo toggle 1
        sys.argv = ["todo", "toggle", str(task_id)]
        
        # Capture the output from CLI
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_toggle()
        
        output = captured_output.getvalue().strip()
        assert output == f"Task {task_id} marked as completed"
        
        # Verify the task status was updated in the TaskManager
        updated_task = self.cli.task_manager.get_task(task_id)
        assert updated_task is not None
        assert updated_task.completed is True
    
    def test_toggle_task_multiple_times_integration(self):
        """Test toggling a task status multiple times."""
        # Add a task first
        task_id = self.cli.task_manager.add_task("Test Task", "Test Description")
        
        # Verify it's initially pending
        task = self.cli.task_manager.get_task(task_id)
        assert task.completed is False
        
        # Toggle 1: pending -> completed
        sys.argv = ["todo", "toggle", str(task_id)]
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_toggle()
        
        assert captured_output.getvalue().strip() == f"Task {task_id} marked as completed"
        assert self.cli.task_manager.get_task(task_id).completed is True
        
        # Toggle 2: completed -> pending
        sys.argv = ["todo", "toggle", str(task_id)]
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_toggle()
        
        assert captured_output.getvalue().strip() == f"Task {task_id} marked as pending"
        assert self.cli.task_manager.get_task(task_id).completed is False
        
        # Toggle 3: pending -> completed
        sys.argv = ["todo", "toggle", str(task_id)]
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_toggle()
        
        assert captured_output.getvalue().strip() == f"Task {task_id} marked as completed"
        assert self.cli.task_manager.get_task(task_id).completed is True
    
    def test_toggle_nonexistent_task_error_integration(self):
        """Test that CLI properly handles errors when toggling non-existent tasks."""
        # Simulate command: todo toggle 999
        sys.argv = ["todo", "toggle", "999"]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_toggle()
        
        output = captured_output.getvalue().strip()
        assert output == "Error: Task with ID 999 does not exist"
        
        # Verify no tasks exist
        tasks = self.cli.task_manager.get_all_tasks()
        assert len(tasks) == 0
    
    def test_toggle_task_preserves_other_attributes_integration(self):
        """Test that toggling a task preserves its other attributes."""
        # Add a task first
        task_id = self.cli.task_manager.add_task("Original Title", "Original Description")
        
        # Verify initial state
        task = self.cli.task_manager.get_task(task_id)
        assert task.title == "Original Title"
        assert task.description == "Original Description"
        assert task.completed is False
        
        # Toggle the task status
        sys.argv = ["todo", "toggle", str(task_id)]
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_toggle()
        
        assert captured_output.getvalue().strip() == f"Task {task_id} marked as completed"
        
        # Verify other attributes are preserved
        updated_task = self.cli.task_manager.get_task(task_id)
        assert updated_task.title == "Original Title"  # Title preserved
        assert updated_task.description == "Original Description"  # Description preserved
        assert updated_task.completed is True  # Status changed
        assert updated_task.id == task_id  # ID preserved
    
    def test_toggle_multiple_tasks_integration(self):
        """Test toggling multiple tasks."""
        # Add multiple tasks
        id1 = self.cli.task_manager.add_task("Task 1", "Description 1")
        id2 = self.cli.task_manager.add_task("Task 2", "Description 2")
        id3 = self.cli.task_manager.add_task("Task 3", "Description 3")
        
        # Initially all should be pending
        tasks = self.cli.task_manager.get_all_tasks()
        for task in tasks:
            assert task.completed is False
        
        # Toggle task 2 to completed
        sys.argv = ["todo", "toggle", str(id2)]
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_toggle()
        
        assert captured_output.getvalue().strip() == f"Task {id2} marked as completed"
        
        # Verify only task 2 is completed
        task1 = self.cli.task_manager.get_task(id1)
        task2 = self.cli.task_manager.get_task(id2)
        task3 = self.cli.task_manager.get_task(id3)
        
        assert task1.completed is False
        assert task2.completed is True
        assert task3.completed is False
        
        # Toggle task 1 to completed
        sys.argv = ["todo", "toggle", str(id1)]
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_toggle()
        
        assert captured_output.getvalue().strip() == f"Task {id1} marked as completed"
        
        # Verify task 1 and 2 are completed, task 3 is pending
        task1 = self.cli.task_manager.get_task(id1)
        task2 = self.cli.task_manager.get_task(id2)
        task3 = self.cli.task_manager.get_task(id3)
        
        assert task1.completed is True
        assert task2.completed is True
        assert task3.completed is False
    
    def test_cli_toggle_matches_task_manager_state(self):
        """Test that CLI toggle output matches the internal TaskManager state."""
        # Add a task
        task_id = self.cli.task_manager.add_task("Test Task", "Test Description")
        
        # Verify initial state through TaskManager directly
        direct_task = self.cli.task_manager.get_task(task_id)
        assert direct_task.completed is False
        
        # Toggle via CLI
        sys.argv = ["todo", "toggle", str(task_id)]
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_toggle()
        
        output = captured_output.getvalue().strip()
        assert output == f"Task {task_id} marked as completed"
        
        # Verify state matches through TaskManager directly
        direct_task = self.cli.task_manager.get_task(task_id)
        assert direct_task.completed is True
        assert direct_task.title == "Test Task"
        assert direct_task.description == "Test Description"