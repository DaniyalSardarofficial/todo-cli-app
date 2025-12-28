"""
Task data model for the Todo In-Memory Console Application.

This module defines the Task entity with its fields, validation rules,
and state transition methods as specified in the data model documentation.

:author: Todo App Development Team
:date: 2025-12-28
:module: models.task
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item with an ID, title, description, and completed status.
    
    Attributes:
        id (int): Unique identifier, auto-incrementing starting from 1
        title (str): Task title, maximum 100 characters, cannot be empty or whitespace-only
        description (str): Task description, maximum 500 characters
        completed (bool): Status indicator, True for completed, False for pending
    """
    
    id: int
    title: str
    description: str
    completed: bool = False
    
    def __post_init__(self):
        """Validate the task after initialization."""
        self.validate()
    
    def validate(self):
        """Validate the task fields according to the specification."""
        # Validate ID
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError("ID must be a positive integer")
        
        # Validate title
        if not isinstance(self.title, str):
            raise ValueError("Title must be a string")
        
        # Check for empty or whitespace-only title (after trimming)
        title_trimmed = self.title.strip()
        if not title_trimmed:
            raise ValueError("Title cannot be empty or whitespace-only")
        
        # Check title length
        if len(title_trimmed) > 100:
            raise ValueError("Title exceeds 100 character limit")
        
        # Update title to the trimmed version
        self.title = title_trimmed
        
        # Validate description
        if not isinstance(self.description, str):
            raise ValueError("Description must be a string")
        
        if len(self.description) > 500:
            raise ValueError("Description exceeds 500 character limit")
        
        # Validate completed status
        if not isinstance(self.completed, bool):
            raise ValueError("Completed status must be a boolean value")
    
    def toggle_status(self):
        """Toggle the completion status of the task."""
        self.completed = not self.completed
        return self.completed