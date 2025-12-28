"""
Task Manager service for the Todo In-Memory Console Application.

This module provides methods for managing tasks in memory,
following the specification in the data model and contracts.

:author: Todo App Development Team
:date: 2025-12-28
:module: services.task_manager
"""
from typing import Dict, List, Optional
from src.models.task import Task


class TaskManager:
    """
    Manages tasks in memory with an auto-incrementing ID system.
    
    Tasks are stored in a dictionary with ID as key and Task object as value.
    A separate integer variable tracks the next available ID.
    """
    
    def __init__(self):
        """Initialize the Task Manager with an empty task dictionary and starting ID of 1."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1
    
    def add_task(self, title: str, description: str = "") -> int:
        """
        Add a new task with a title and optional description.
        
        Args:
            title (str): The task title (1-100 characters)
            description (str): The task description (0-500 characters, optional)
            
        Returns:
            int: The ID of the newly created task
            
        Raises:
            ValueError: If title is empty, whitespace-only, or exceeds 100 characters
            ValueError: If description exceeds 500 characters
        """
        # Validate title and description length
        title_stripped = title.strip()
        if not title_stripped:
            raise ValueError("Error: Task title cannot be empty")
        
        if len(title_stripped) > 100:
            raise ValueError("Error: Task title exceeds 100 character limit")
        
        if len(description) > 500:
            raise ValueError("Error: Task description exceeds 500 character limit")
        
        # Create a new task with the next available ID
        task = Task(
            id=self._next_id,
            title=title_stripped,
            description=description,
            completed=False
        )
        
        # Add the task to the dictionary
        self._tasks[self._next_id] = task
        
        # Save the current ID for return
        task_id = self._next_id
        
        # Increment the next ID
        self._next_id += 1
        
        return task_id
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.
        
        Args:
            task_id (int): The ID of the task to retrieve
            
        Returns:
            Task: The task object if found, None otherwise
        """
        return self._tasks.get(task_id)
    
    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks.
        
        Returns:
            List[Task]: A list of all task objects
        """
        return list(self._tasks.values())
    
    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update an existing task with new title and/or description.
        
        Args:
            task_id (int): The ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task
            
        Returns:
            bool: True if the task was updated successfully, False if the task doesn't exist
            
        Raises:
            ValueError: If title or description exceeds character limits
        """
        # Check if task exists
        if task_id not in self._tasks:
            return False
        
        task = self._tasks[task_id]
        
        # Update title if provided
        if title is not None:
            title_stripped = title.strip()
            if not title_stripped:
                raise ValueError("Error: Task title cannot be empty")
            
            if len(title_stripped) > 100:
                raise ValueError("Error: Task title exceeds 100 character limit")
            
            task.title = title_stripped
        
        # Update description if provided
        if description is not None:
            if len(description) > 500:
                raise ValueError("Error: Task description exceeds 500 character limit")
            
            task.description = description
        
        return True
    
    def toggle_task_status(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task.
        
        Args:
            task_id (int): The ID of the task to toggle
            
        Returns:
            bool: True if the task status was toggled successfully, False if the task doesn't exist
        """
        # Check if task exists
        if task_id not in self._tasks:
            return False
        
        # Toggle the task's completion status
        task = self._tasks[task_id]
        task.toggle_status()
        
        return True
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.
        
        Args:
            task_id (int): The ID of the task to delete
            
        Returns:
            bool: True if the task was deleted successfully, False if the task doesn't exist
        """
        # Check if task exists
        if task_id not in self._tasks:
            return False
        
        # Delete the task
        del self._tasks[task_id]
        
        return True
    
    def task_exists(self, task_id: int) -> bool:
        """
        Check if a task with the given ID exists.
        
        Args:
            task_id (int): The ID to check for existence
            
        Returns:
            bool: True if the task exists, False otherwise
        """
        return task_id in self._tasks