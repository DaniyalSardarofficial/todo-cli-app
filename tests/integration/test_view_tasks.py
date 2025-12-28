"""
Integration tests for the view tasks functionality.

Tests the complete view tasks workflow from CLI to TaskManager.
"""
import sys
from io import StringIO
from unittest.mock import patch
from src.cli.main import TodoCLI
from src.services.task_manager import TaskManager


class TestViewTasksIntegration:
    """Integration tests for the view tasks functionality."""
    
    def setup_method(self):
        """Set up a fresh CLI instance for each test."""
        self.cli = TodoCLI()
        # Reset the task manager to start with a clean state
        self.cli.task_manager = TaskManager()
    
    def test_view_tasks_integration_full_workflow(self):
        """Test the complete workflow of viewing tasks through CLI."""
        # Add some tasks first
        task1_id = self.cli.task_manager.add_task("First Task", "Description 1")
        task2_id = self.cli.task_manager.add_task("Second Task", "Description 2")
        self.cli.task_manager.toggle_task_status(task2_id)  # Mark second task as complete
        
        # Capture the output from the CLI view command
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            # Reset sys.argv to simulate clean command invocation
            sys.argv = ["todo", "view"]
            # Simulate the CLI run with just the view command
            self.cli.handle_view()
        
        output = captured_output.getvalue().strip()
        
        # Verify the output contains the expected elements
        assert "ID" in output and "Status" in output and "Title" in output
        assert str(task1_id) in output  # Task 1 ID should be in output
        assert str(task2_id) in output  # Task 2 ID should be in output
        assert "First Task" in output
        assert "Second Task" in output
        assert "Pending" in output  # Task 1 status
        assert "Completed" in output  # Task 2 status
    
    def test_view_tasks_empty_state_integration(self):
        """Test viewing tasks when no tasks exist."""
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            # Reset sys.argv to simulate clean command invocation
            sys.argv = ["todo", "view"]
            self.cli.handle_view()

        output = captured_output.getvalue().strip()
        assert output == "No tasks found."
        
        # Verify no tasks exist in the task manager
        tasks = self.cli.task_manager.get_all_tasks()
        assert len(tasks) == 0
    
    def test_view_tasks_after_modifications_integration(self):
        """Test viewing tasks after various modifications."""
        # Add tasks
        id1 = self.cli.task_manager.add_task("Original Task 1", "Desc 1")
        id2 = self.cli.task_manager.add_task("Original Task 2", "Desc 2")
        
        # Update one task
        self.cli.task_manager.update_task(id1, title="Updated Task 1", description="Updated Desc 1")
        
        # Toggle status of another
        self.cli.task_manager.toggle_task_status(id2)
        
        # Delete one task
        self.cli.task_manager.delete_task(id1)
        
        # View remaining tasks
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            # Reset sys.argv to simulate clean command invocation
            sys.argv = ["todo", "view"]
            self.cli.handle_view()

        output = captured_output.getvalue().strip()

        # Only task 2 should remain
        assert str(id1) not in output  # Task 1 was deleted
        assert str(id2) in output     # Task 2 should still be there
        assert "Original Task 1" not in output  # Original name for task 1 shouldn't appear (it was updated)
        assert "Completed" in output  # Task 2 should be completed
        assert "No tasks found" not in output  # Should not show empty message
    
    def test_cli_view_matches_task_manager_state(self):
        """Test that CLI view output matches the internal TaskManager state."""
        # Add tasks through TaskManager directly
        id1 = self.cli.task_manager.add_task("Task 1", "Description 1")
        id2 = self.cli.task_manager.add_task("Task 2", "Description 2")
        self.cli.task_manager.toggle_task_status(id2)  # Mark as complete
        
        # Get tasks from TaskManager directly
        direct_tasks = self.cli.task_manager.get_all_tasks()
        
        # Capture the CLI view output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            # Reset sys.argv to simulate clean command invocation
            sys.argv = ["todo", "view"]
            self.cli.handle_view()

        output = captured_output.getvalue()

        # Verify the output contains information matching the direct tasks
        for task in direct_tasks:
            assert str(task.id) in output
            assert task.title in output
            assert task.description in output
            status = "Completed" if task.completed else "Pending"
            assert status in output