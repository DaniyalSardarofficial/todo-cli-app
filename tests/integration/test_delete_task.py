"""
Integration tests for the delete task functionality.

Tests the complete delete task workflow from CLI to TaskManager.
"""
import sys
from io import StringIO
from unittest.mock import patch
from src.cli.main import TodoCLI
from src.services.task_manager import TaskManager


class TestDeleteTaskIntegration:
    """Integration tests for the delete task functionality."""
    
    def setup_method(self):
        """Set up a fresh CLI instance for each test."""
        self.cli = TodoCLI()
        # Reset the task manager to start with a clean state
        self.cli.task_manager = TaskManager()
    
    def test_delete_task_integration_full_workflow(self):
        """Test the complete workflow of deleting a task through CLI to TaskManager."""
        # Add a task first
        task_id = self.cli.task_manager.add_task("Test Task", "Test Description")
        
        # Verify the task exists
        assert self.cli.task_manager.get_task(task_id) is not None
        
        # Simulate command: todo delete 1
        sys.argv = ["todo", "delete", str(task_id)]
        
        # Capture the output from CLI
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_delete()
        
        output = captured_output.getvalue().strip()
        assert output == f"Task {task_id} deleted successfully"
        
        # Verify the task was deleted in the TaskManager
        assert self.cli.task_manager.get_task(task_id) is None
    
    def test_delete_task_and_verify_view_command(self):
        """Test that deleted tasks don't appear in view command output."""
        # Add multiple tasks
        id1 = self.cli.task_manager.add_task("Task 1", "Description 1")
        id2 = self.cli.task_manager.add_task("Task 2", "Description 2")
        id3 = self.cli.task_manager.add_task("Task 3", "Description 3")
        
        # Verify all tasks exist
        all_tasks = self.cli.task_manager.get_all_tasks()
        assert len(all_tasks) == 3
        
        # Delete task 2
        sys.argv = ["todo", "delete", str(id2)]
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_delete()
        
        assert captured_output.getvalue().strip() == f"Task {id2} deleted successfully"
        
        # Use view command to check remaining tasks
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            # Reset sys.argv to simulate clean command invocation
            sys.argv = ["todo", "view"]
            self.cli.handle_view()

        output = captured_output.getvalue()

        # Verify task 2 is gone but tasks 1 and 3 remain
        assert str(id2) not in output  # Task 2 should not be in the output
        assert str(id1) in output     # Task 1 should still be in the output
        assert str(id3) in output     # Task 3 should still be in the output
    
    def test_delete_nonexistent_task_error_integration(self):
        """Test that CLI properly handles errors when deleting non-existent tasks."""
        # Simulate command: todo delete 999
        sys.argv = ["todo", "delete", "999"]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_delete()
        
        output = captured_output.getvalue().strip()
        assert output == "Error: Task with ID 999 does not exist"
        
        # Verify no tasks exist in the manager
        tasks = self.cli.task_manager.get_all_tasks()
        assert len(tasks) == 0
    
    def test_delete_all_tasks_integration(self):
        """Test deleting all tasks."""
        # Add multiple tasks
        id1 = self.cli.task_manager.add_task("Task 1", "Description 1")
        id2 = self.cli.task_manager.add_task("Task 2", "Description 2")
        id3 = self.cli.task_manager.add_task("Task 3", "Description 3")
        
        # Verify all tasks exist
        tasks = self.cli.task_manager.get_all_tasks()
        assert len(tasks) == 3
        
        # Delete all tasks
        for task_id in [id1, id2, id3]:
            sys.argv = ["todo", "delete", str(task_id)]
            captured_output = StringIO()
            with patch("sys.stdout", captured_output):
                self.cli.handle_delete()
            assert captured_output.getvalue().strip() == f"Task {task_id} deleted successfully"
        
        # Verify all tasks are deleted
        tasks = self.cli.task_manager.get_all_tasks()
        assert len(tasks) == 0
        
        # Verify view command shows empty message
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            # Reset sys.argv to simulate clean command invocation
            sys.argv = ["todo", "view"]
            self.cli.handle_view()

        output = captured_output.getvalue().strip()
        assert output == "No tasks found."
    
    def test_delete_task_preserves_ids_integration(self):
        """Test that deleting a task doesn't affect the IDs of other tasks."""
        # Add multiple tasks
        id1 = self.cli.task_manager.add_task("Task 1", "Description 1")
        id2 = self.cli.task_manager.add_task("Task 2", "Description 2")
        id3 = self.cli.task_manager.add_task("Task 3", "Description 3")
        
        # Verify all tasks exist with correct IDs
        assert self.cli.task_manager.get_task(id1) is not None
        assert self.cli.task_manager.get_task(id2) is not None
        assert self.cli.task_manager.get_task(id3) is not None
        assert self.cli.task_manager.get_task(id1).id == id1
        assert self.cli.task_manager.get_task(id2).id == id2
        assert self.cli.task_manager.get_task(id3).id == id3
        
        # Delete task 2
        sys.argv = ["todo", "delete", str(id2)]
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_delete()
        
        assert captured_output.getvalue().strip() == f"Task {id2} deleted successfully"
        
        # Verify tasks 1 and 3 still have their original IDs
        task1 = self.cli.task_manager.get_task(id1)
        task3 = self.cli.task_manager.get_task(id3)
        assert task1 is not None
        assert task3 is not None
        assert task1.id == id1
        assert task3.id == id3
        assert task1.title == "Task 1"
        assert task3.title == "Task 3"
    
    def test_cli_delete_matches_task_manager_state(self):
        """Test that CLI delete behavior matches the internal TaskManager state."""
        # Add a task
        task_id = self.cli.task_manager.add_task("Test Task", "Test Description")
        
        # Verify task exists through TaskManager directly
        direct_task = self.cli.task_manager.get_task(task_id)
        assert direct_task is not None
        assert direct_task.title == "Test Task"
        assert direct_task.description == "Test Description"
        
        # Delete via CLI
        sys.argv = ["todo", "delete", str(task_id)]
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_delete()
        
        output = captured_output.getvalue().strip()
        assert output == f"Task {task_id} deleted successfully"
        
        # Verify task is gone through TaskManager directly
        direct_task = self.cli.task_manager.get_task(task_id)
        assert direct_task is None
        
        # Verify via get_all_tasks
        all_tasks = self.cli.task_manager.get_all_tasks()
        assert len(all_tasks) == 0