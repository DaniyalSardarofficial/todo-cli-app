"""
Contract tests for the CLI commands.

Tests the CLI command interface as specified in the CLI API contract.
"""
import sys
from io import StringIO
from unittest.mock import patch
import pytest
from src.cli.main import TodoCLI
from src.services.task_manager import TaskManager


class TestAddCommandContract:
    """Contract tests for the add command."""
    
    def setup_method(self):
        """Set up a fresh CLI instance for each test."""
        self.cli = TodoCLI()
        # Reset the task manager to start with a clean state
        self.cli.task_manager = TaskManager()
    
    def test_add_command_with_title_and_description(self):
        """Test add command with both title and description."""
        # Simulate command: todo add "Test Title" "Test Description"
        sys.argv = ["todo", "add", "Test Title", "Test Description"]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_add()
        
        output = captured_output.getvalue().strip()
        assert output.startswith("Task added with ID:")
        
        # Verify the task was actually added
        tasks = self.cli.task_manager.get_all_tasks()
        assert len(tasks) == 1
        task = tasks[0]
        assert task.title == "Test Title"
        assert task.description == "Test Description"
        assert task.completed is False
    
    def test_add_command_with_title_only(self):
        """Test add command with only a title."""
        # Simulate command: todo add "Test Title"
        sys.argv = ["todo", "add", "Test Title"]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_add()
        
        output = captured_output.getvalue().strip()
        assert output.startswith("Task added with ID:")
        
        # Verify the task was actually added
        tasks = self.cli.task_manager.get_all_tasks()
        assert len(tasks) == 1
        task = tasks[0]
        assert task.title == "Test Title"
        assert task.description == ""  # Default empty description
        assert task.completed is False
    
    def test_add_command_empty_title_error(self):
        """Test add command with empty title returns error."""
        # Simulate command: todo add "" "Description"
        sys.argv = ["todo", "add", "", "Description"]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_add()
        
        output = captured_output.getvalue().strip()
        assert output == "Error: Task title cannot be empty"
        
        # Verify no task was added
        tasks = self.cli.task_manager.get_all_tasks()
        assert len(tasks) == 0
    
    def test_add_command_whitespace_only_title_error(self):
        """Test add command with whitespace-only title returns error."""
        # Simulate command: todo add "   " "Description"
        sys.argv = ["todo", "add", "   ", "Description"]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_add()
        
        output = captured_output.getvalue().strip()
        assert output == "Error: Task title cannot be empty"
        
        # Verify no task was added
        tasks = self.cli.task_manager.get_all_tasks()
        assert len(tasks) == 0
    
    def test_add_command_title_length_limit(self):
        """Test add command with title exceeding 100 characters returns error."""
        # Create a title with 101 characters
        long_title = "A" * 101
        sys.argv = ["todo", "add", long_title, "Description"]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_add()
        
        output = captured_output.getvalue().strip()
        assert output == "Error: Task title exceeds 100 character limit"
        
        # Verify no task was added
        tasks = self.cli.task_manager.get_all_tasks()
        assert len(tasks) == 0
    
    def test_add_command_description_length_limit(self):
        """Test add command with description exceeding 500 characters returns error."""
        # Create a description with 501 characters
        long_description = "A" * 501
        sys.argv = ["todo", "add", "Title", long_description]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_add()
        
        output = captured_output.getvalue().strip()
        assert output == "Error: Task description exceeds 500 character limit"
        
        # Verify no task was added
        tasks = self.cli.task_manager.get_all_tasks()
        assert len(tasks) == 0


class TestViewCommandContract:
    """Contract tests for the view command."""
    
    def setup_method(self):
        """Set up a fresh CLI instance for each test."""
        self.cli = TodoCLI()
        # Reset the task manager to start with a clean state
        self.cli.task_manager = TaskManager()
    
    def test_view_command_empty_list(self):
        """Test view command when no tasks exist."""
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            # Reset sys.argv to simulate clean command invocation
            sys.argv = ["todo", "view"]
            self.cli.handle_view()

        output = captured_output.getvalue().strip()
        assert output == "No tasks found."
    
    def test_view_command_single_task(self):
        """Test view command with a single task."""
        # Add a task first
        self.cli.task_manager.add_task("Test Task", "Test Description")

        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            # Reset sys.argv to simulate clean command invocation
            sys.argv = ["todo", "view"]
            self.cli.handle_view()

        output_lines = captured_output.getvalue().strip().split('\n')
        assert len(output_lines) == 3  # Header, separator, task line
        assert "ID" in output_lines[0] and "Status" in output_lines[0]
        assert output_lines[1].startswith("-")  # Separator line
        assert "1" in output_lines[2]  # Task ID
        assert "Pending" in output_lines[2]  # Status
        assert "Test Task" in output_lines[2]  # Title
        assert "Test Description" in output_lines[2]  # Description
    
    def test_view_command_multiple_tasks(self):
        """Test view command with multiple tasks."""
        # Add multiple tasks
        self.cli.task_manager.add_task("First Task", "Description 1")
        self.cli.task_manager.add_task("Second Task", "Description 2")
        # Let's also complete the second task
        self.cli.task_manager.toggle_task_status(2)
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            # Reset sys.argv to simulate clean command invocation
            sys.argv = ["todo", "view"]
            self.cli.handle_view()

        output_lines = captured_output.getvalue().strip().split('\n')

        # Should have header, separator, and 2 task lines
        assert len(output_lines) == 4
        assert "ID" in output_lines[0] and "Status" in output_lines[0]
        assert output_lines[1].startswith("-")  # Separator line

        # Check that both tasks are displayed
        task_lines = output_lines[2:]
        task_line_1 = next(line for line in task_lines if "1" in line)
        task_line_2 = next(line for line in task_lines if "2" in line)

        assert "Pending" in task_line_1  # First task is pending
        assert "Completed" in task_line_2  # Second task is completed
        assert "First Task" in task_line_1
        assert "Second Task" in task_line_2
    
    def test_view_command_with_long_titles_descriptions(self):
        """Test view command properly truncates long titles and descriptions."""
        # Add a task with a very long title and description
        long_title = "A" * 40  # This should be truncated
        long_description = "B" * 50  # This should be shown in full since it's < 40 chars
        self.cli.task_manager.add_task(long_title, long_description)
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            # Reset sys.argv to simulate clean command invocation
            sys.argv = ["todo", "view"]
            self.cli.handle_view()

        output_lines = captured_output.getvalue().strip().split('\n')
        assert len(output_lines) == 3  # Header, separator, task line

        task_line = output_lines[2]
        # Check that the long title was truncated with "..."
        assert "..." in task_line


class TestUpdateCommandContract:
    """Contract tests for the update command."""
    
    def setup_method(self):
        """Set up a fresh CLI instance for each test."""
        self.cli = TodoCLI()
        # Reset the task manager to start with a clean state
        self.cli.task_manager = TaskManager()
    
    def test_update_command_title_only(self):
        """Test update command with only title."""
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
        
        # Verify the task was updated
        task = self.cli.task_manager.get_task(task_id)
        assert task.title == "New Title"
        assert task.description == "Original Description"  # Should remain unchanged
    
    def test_update_command_description_only(self):
        """Test update command with only description."""
        # Add a task first
        task_id = self.cli.task_manager.add_task("Original Title", "Original Description")
        
        # Simulate command: todo update 1 "" "New Description"
        # We need to pass an empty string as the second parameter
        sys.argv = ["todo", "update", str(task_id), "", "New Description"]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_update()
        
        output = captured_output.getvalue().strip()
        assert output == f"Task {task_id} updated successfully"
        
        # Verify the task was updated
        task = self.cli.task_manager.get_task(task_id)
        assert task.title == "Original Title"  # Should remain unchanged
        assert task.description == "New Description"
    
    def test_update_command_both_title_and_description(self):
        """Test update command with both title and description."""
        # Add a task first
        task_id = self.cli.task_manager.add_task("Original Title", "Original Description")
        
        # Simulate command: todo update 1 "New Title" "New Description"
        sys.argv = ["todo", "update", str(task_id), "New Title", "New Description"]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_update()
        
        output = captured_output.getvalue().strip()
        assert output == f"Task {task_id} updated successfully"
        
        # Verify the task was updated
        task = self.cli.task_manager.get_task(task_id)
        assert task.title == "New Title"
        assert task.description == "New Description"
    
    def test_update_command_nonexistent_id_error(self):
        """Test update command with non-existent task ID returns error."""
        # Simulate command: todo update 999 "New Title"
        sys.argv = ["todo", "update", "999", "New Title"]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_update()
        
        output = captured_output.getvalue().strip()
        assert output == "Error: Task with ID 999 does not exist"
    
    def test_update_command_invalid_id_error(self):
        """Test update command with invalid ID returns error."""
        # Simulate command: todo update invalid_id "New Title"
        sys.argv = ["todo", "update", "invalid", "New Title"]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_update()
        
        output = captured_output.getvalue().strip()
        assert output == "Error: Task ID must be an integer"
    
    def test_update_command_title_length_limit(self):
        """Test update command with title exceeding 100 characters returns error."""
        # Add a task first
        task_id = self.cli.task_manager.add_task("Original Title", "Original Description")
        
        # Create a title with 101 characters
        long_title = "A" * 101
        
        # Simulate command: todo update 1 "Very Long Title..." "New Description"
        sys.argv = ["todo", "update", str(task_id), long_title, "New Description"]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_update()
        
        output = captured_output.getvalue().strip()
        assert output == "Error: Task title exceeds 100 character limit"
        
        # Verify the task was not updated
        task = self.cli.task_manager.get_task(task_id)
        assert task.title == "Original Title"
        assert task.description == "Original Description"
    
    def test_update_command_description_length_limit(self):
        """Test update command with description exceeding 500 characters returns error."""
        # Add a task first
        task_id = self.cli.task_manager.add_task("Original Title", "Original Description")
        
        # Create a description with 501 characters
        long_description = "A" * 501
        
        # Simulate command: todo update 1 "New Title" "Very Long Description..."
        sys.argv = ["todo", "update", str(task_id), "New Title", long_description]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_update()
        
        output = captured_output.getvalue().strip()
        assert output == "Error: Task description exceeds 500 character limit"
        
        # Verify the task was not updated
        task = self.cli.task_manager.get_task(task_id)
        assert task.title == "Original Title"
        assert task.description == "Original Description"
    
    def test_update_command_empty_title_error(self):
        """Test update command with empty title returns error."""
        # Add a task first
        task_id = self.cli.task_manager.add_task("Original Title", "Original Description")
        
        # Simulate command: todo update 1 "" "New Description"
        sys.argv = ["todo", "update", str(task_id), "", "New Description"]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_update()
        
        output = captured_output.getvalue().strip()
        assert output == "Error: Task title cannot be empty"
        
        # Verify the task was not updated
        task = self.cli.task_manager.get_task(task_id)
        assert task.title == "Original Title"
        assert task.description == "Original Description"
    
    def test_update_command_whitespace_only_title_error(self):
        """Test update command with whitespace-only title returns error."""
        # Add a task first
        task_id = self.cli.task_manager.add_task("Original Title", "Original Description")
        
        # Simulate command: todo update 1 "   " "New Description"
        sys.argv = ["todo", "update", str(task_id), "   ", "New Description"]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_update()
        
        output = captured_output.getvalue().strip()
        assert output == "Error: Task title cannot be empty"
        
        # Verify the task was not updated
        task = self.cli.task_manager.get_task(task_id)
        assert task.title == "Original Title"
        assert task.description == "Original Description"


class TestToggleCommandContract:
    """Contract tests for the toggle command."""
    
    def setup_method(self):
        """Set up a fresh CLI instance for each test."""
        self.cli = TodoCLI()
        # Reset the task manager to start with a clean state
        self.cli.task_manager = TaskManager()
    
    def test_toggle_command_mark_completed(self):
        """Test toggle command to mark a task as completed."""
        # Add a task first
        task_id = self.cli.task_manager.add_task("Test Task", "Test Description")
        
        # Verify it's initially pending
        initial_task = self.cli.task_manager.get_task(task_id)
        assert initial_task.completed is False
        
        # Simulate command: todo toggle 1
        sys.argv = ["todo", "toggle", str(task_id)]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_toggle()
        
        output = captured_output.getvalue().strip()
        assert output == f"Task {task_id} marked as completed"
        
        # Verify the task status changed
        updated_task = self.cli.task_manager.get_task(task_id)
        assert updated_task.completed is True
    
    def test_toggle_command_mark_pending(self):
        """Test toggle command to mark a completed task as pending."""
        # Add and complete a task
        task_id = self.cli.task_manager.add_task("Test Task", "Test Description")
        self.cli.task_manager.toggle_task_status(task_id)  # Mark as completed
        
        # Verify it's initially completed
        initial_task = self.cli.task_manager.get_task(task_id)
        assert initial_task.completed is True
        
        # Simulate command: todo toggle 1
        sys.argv = ["todo", "toggle", str(task_id)]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_toggle()
        
        output = captured_output.getvalue().strip()
        assert output == f"Task {task_id} marked as pending"
        
        # Verify the task status changed
        updated_task = self.cli.task_manager.get_task(task_id)
        assert updated_task.completed is False
    
    def test_toggle_command_nonexistent_id_error(self):
        """Test toggle command with non-existent task ID returns error."""
        # Simulate command: todo toggle 999
        sys.argv = ["todo", "toggle", "999"]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_toggle()
        
        output = captured_output.getvalue().strip()
        assert output == "Error: Task with ID 999 does not exist"
    
    def test_toggle_command_invalid_id_error(self):
        """Test toggle command with invalid ID returns error."""
        # Simulate command: todo toggle invalid
        sys.argv = ["todo", "toggle", "invalid"]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_toggle()
        
        output = captured_output.getvalue().strip()
        assert output == "Error: Task ID must be an integer"


class TestDeleteCommandContract:
    """Contract tests for the delete command."""
    
    def setup_method(self):
        """Set up a fresh CLI instance for each test."""
        self.cli = TodoCLI()
        # Reset the task manager to start with a clean state
        self.cli.task_manager = TaskManager()
    
    def test_delete_command_success(self):
        """Test delete command successfully deletes a task."""
        # Add a task first
        task_id = self.cli.task_manager.add_task("Test Task", "Test Description")
        
        # Verify the task exists
        assert self.cli.task_manager.get_task(task_id) is not None
        
        # Simulate command: todo delete 1
        sys.argv = ["todo", "delete", str(task_id)]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_delete()
        
        output = captured_output.getvalue().strip()
        assert output == f"Task {task_id} deleted successfully"
        
        # Verify the task is deleted
        assert self.cli.task_manager.get_task(task_id) is None
    
    def test_delete_command_multiple_tasks(self):
        """Test delete command with multiple tasks."""
        # Add multiple tasks
        id1 = self.cli.task_manager.add_task("Task 1", "Description 1")
        id2 = self.cli.task_manager.add_task("Task 2", "Description 2")
        id3 = self.cli.task_manager.add_task("Task 3", "Description 3")
        
        # Verify all tasks exist
        assert self.cli.task_manager.get_task(id1) is not None
        assert self.cli.task_manager.get_task(id2) is not None
        assert self.cli.task_manager.get_task(id3) is not None
        
        # Delete task 2
        sys.argv = ["todo", "delete", str(id2)]
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_delete()
        
        assert captured_output.getvalue().strip() == f"Task {id2} deleted successfully"
        
        # Verify only task 2 is deleted
        assert self.cli.task_manager.get_task(id1) is not None  # Task 1 still exists
        assert self.cli.task_manager.get_task(id2) is None     # Task 2 is deleted
        assert self.cli.task_manager.get_task(id3) is not None # Task 3 still exists
    
    def test_delete_command_nonexistent_id_error(self):
        """Test delete command with non-existent task ID returns error."""
        # Simulate command: todo delete 999
        sys.argv = ["todo", "delete", "999"]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_delete()
        
        output = captured_output.getvalue().strip()
        assert output == "Error: Task with ID 999 does not exist"
    
    def test_delete_command_invalid_id_error(self):
        """Test delete command with invalid ID returns error."""
        # Simulate command: todo delete invalid
        sys.argv = ["todo", "delete", "invalid"]
        
        # Capture the output
        captured_output = StringIO()
        with patch("sys.stdout", captured_output):
            self.cli.handle_delete()
        
        output = captured_output.getvalue().strip()
        assert output == "Error: Task ID must be an integer"