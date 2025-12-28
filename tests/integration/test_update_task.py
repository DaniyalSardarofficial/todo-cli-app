"""
Integration tests for the update task functionality.

Tests the complete update task workflow from CLI to TaskManager.
"""
import sys
from io import StringIO
from unittest.mock import patch
from src.cli.main import TodoCLI
from src.services.task_manager import TaskManager


class TestUpdateTaskIntegration:
    """Integration tests for the update task functionality."""
    
    def setup_method(self):
        """Set up a fresh CLI instance for each test."""
        self.cli = TodoCLI()
        # Reset the task manager to start with a clean state
        self.cli.task_manager = TaskManager()
    
    def test_update_task_integration_full_workflow(self):
        """Test the complete workflow of updating a task through CLI to TaskManager."""
        # Add a task first
        original_id = self.cli.task_manager.add_task("Original Title", "Original Description")
        
        # Simulate command: todo update 1 "New Title" "New Description"
        sys.argv = ["todo", "update", str(original_id), "New Title", "New Description"]
        
        # Capture the output from CLI
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_update()
        
        output = captured_output.getvalue().strip()
        assert output == f"Task {original_id} updated successfully"
        
        # Verify the task was updated in the TaskManager
        updated_task = self.cli.task_manager.get_task(original_id)
        assert updated_task is not None
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"
        assert updated_task.completed is False  # Status should remain unchanged
    
    def test_update_task_title_only_integration(self):
        """Test updating only the title of a task."""
        # Add a task first
        task_id = self.cli.task_manager.add_task("Original Title", "Original Description")
        
        # Simulate command: todo update 1 "New Title"
        sys.argv = ["todo", "update", str(task_id), "New Title"]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_update()
        
        output = captured_output.getvalue().strip()
        assert output == f"Task {task_id} updated successfully"
        
        # Verify only the title was updated
        updated_task = self.cli.task_manager.get_task(task_id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original Description"  # Should remain unchanged
        assert updated_task.completed is False  # Status should remain unchanged
    
    def test_update_task_description_only_integration(self):
        """Test updating only the description of a task."""
        # Add a task first
        task_id = self.cli.task_manager.add_task("Original Title", "Original Description")
        
        # Simulate command: todo update 1 "" "New Description" (empty title indicates no change)
        sys.argv = ["todo", "update", str(task_id), "", "New Description"]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_update()
        
        output = captured_output.getvalue().strip()
        assert output == f"Task {task_id} updated successfully"
        
        # Verify only the description was updated
        updated_task = self.cli.task_manager.get_task(task_id)
        assert updated_task.title == "Original Title"  # Should remain unchanged
        assert updated_task.description == "New Description"
        assert updated_task.completed is False  # Status should remain unchanged
    
    def test_update_task_with_completed_status_preserved(self):
        """Test that updating a task preserves its completion status."""
        # Add and complete a task
        task_id = self.cli.task_manager.add_task("Original Title", "Original Description")
        self.cli.task_manager.toggle_task_status(task_id)  # Mark as completed
        
        # Verify it's completed
        task = self.cli.task_manager.get_task(task_id)
        assert task.completed is True
        
        # Update the task
        sys.argv = ["todo", "update", str(task_id), "New Title", "New Description"]
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_update()
        
        output = captured_output.getvalue().strip()
        assert output == f"Task {task_id} updated successfully"
        
        # Verify the task was updated but status remained completed
        updated_task = self.cli.task_manager.get_task(task_id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"
        assert updated_task.completed is True  # Status should remain completed
    
    def test_update_nonexistent_task_error_integration(self):
        """Test that CLI properly handles errors when updating non-existent tasks."""
        # Simulate command: todo update 999 "New Title"
        sys.argv = ["todo", "update", "999", "New Title"]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_update()
        
        output = captured_output.getvalue().strip()
        assert output == "Error: Task with ID 999 does not exist"
        
        # Verify no tasks exist
        tasks = self.cli.task_manager.get_all_tasks()
        assert len(tasks) == 0
    
    def test_update_task_validation_integration(self):
        """Test that CLI properly handles validation errors from TaskManager."""
        # Add a task first
        task_id = self.cli.task_manager.add_task("Original Title", "Original Description")
        
        # Try to update with an empty title
        sys.argv = ["todo", "update", str(task_id), "", "New Description"]
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_update()
        
        output = captured_output.getvalue().strip()
        assert output == "Error: Task title cannot be empty"
        
        # Verify the task was not updated
        task = self.cli.task_manager.get_task(task_id)
        assert task.title == "Original Title"
        assert task.description == "Original Description"
    
    def test_multiple_updates_integration(self):
        """Test multiple updates to the same task."""
        # Add a task first
        task_id = self.cli.task_manager.add_task("Original Title", "Original Description")
        
        # First update
        sys.argv = ["todo", "update", str(task_id), "First Update", "First Description Update"]
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_update()
        
        assert captured_output.getvalue().strip() == f"Task {task_id} updated successfully"
        
        # Verify first update
        task = self.cli.task_manager.get_task(task_id)
        assert task.title == "First Update"
        assert task.description == "First Description Update"
        
        # Second update
        sys.argv = ["todo", "update", str(task_id), "Second Update"]
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_update()
        
        assert captured_output.getvalue().strip() == f"Task {task_id} updated successfully"
        
        # Verify second update (only title changed)
        task = self.cli.task_manager.get_task(task_id)
        assert task.title == "Second Update"
        assert task.description == "First Description Update"  # Should remain unchanged