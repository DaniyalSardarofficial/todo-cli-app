"""
Unit tests for the Task model.

Tests the Task data model validation rules as specified in the data model documentation.
"""
import pytest
from src.models.task import Task


class TestTaskModel:
    """Test cases for the Task data model."""
    
    def test_task_creation_valid(self):
        """Test creating a task with valid parameters."""
        task = Task(id=1, title="Valid Task", description="A valid task description", completed=False)
        assert task.id == 1
        assert task.title == "Valid Task"
        assert task.description == "A valid task description"
        assert task.completed is False
    
    def test_task_creation_valid_completed(self):
        """Test creating a task with completed status."""
        task = Task(id=2, title="Completed Task", description="A completed task", completed=True)
        assert task.id == 2
        assert task.title == "Completed Task"
        assert task.description == "A completed task"
        assert task.completed is True
    
    def test_task_validation_id_positive(self):
        """Test that ID must be a positive integer."""
        with pytest.raises(ValueError, match="ID must be a positive integer"):
            Task(id=0, title="Task", description="", completed=False)
        
        with pytest.raises(ValueError, match="ID must be a positive integer"):
            Task(id=-1, title="Task", description="", completed=False)
        
        with pytest.raises(ValueError, match="ID must be a positive integer"):
            Task(id="invalid", title="Task", description="", completed=False)
    
    def test_task_validation_title_not_empty(self):
        """Test that title cannot be empty."""
        with pytest.raises(ValueError, match="Title cannot be empty or whitespace-only"):
            Task(id=1, title="", description="", completed=False)
    
    def test_task_validation_title_not_whitespace_only(self):
        """Test that title cannot be whitespace-only."""
        with pytest.raises(ValueError, match="Title cannot be empty or whitespace-only"):
            Task(id=1, title="   ", description="", completed=False)
        
        with pytest.raises(ValueError, match="Title cannot be empty or whitespace-only"):
            Task(id=1, title="\t\n", description="", completed=False)
    
    def test_task_validation_title_length(self):
        """Test that title must be between 1 and 100 characters."""
        # Valid length
        Task(id=1, title="A" * 100, description="", completed=False)
        
        # Too long title
        with pytest.raises(ValueError, match="Title exceeds 100 character limit"):
            Task(id=1, title="A" * 101, description="", completed=False)
    
    def test_task_validation_description_length(self):
        """Test that description cannot exceed 500 characters."""
        # Valid length
        Task(id=1, title="Title", description="A" * 500, completed=False)
        
        # Too long description
        with pytest.raises(ValueError, match="Description exceeds 500 character limit"):
            Task(id=1, title="Title", description="A" * 501, completed=False)
    
    def test_task_validation_completed_status(self):
        """Test that completed status must be a boolean value."""
        with pytest.raises(ValueError, match="Completed status must be a boolean value"):
            Task(id=1, title="Task", description="", completed="not_boolean")
    
    def test_task_title_trimming(self):
        """Test that title is automatically trimmed."""
        task = Task(id=1, title="  Trimmed Title  ", description="Desc", completed=False)
        assert task.title == "Trimmed Title"
    
    def test_task_toggle_status(self):
        """Test toggling task completion status."""
        task = Task(id=1, title="Task", description="", completed=False)
        
        # Toggle from False to True
        new_status = task.toggle_status()
        assert new_status is True
        assert task.completed is True
        
        # Toggle from True to False
        new_status = task.toggle_status()
        assert new_status is False
        assert task.completed is False