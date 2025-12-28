# Data Model: Todo In-Memory Console Application

## Task Entity

### Fields
- `id` (int): Unique identifier, auto-incrementing starting from 1
- `title` (str): Task title, maximum 100 characters, cannot be empty or whitespace-only
- `description` (str): Task description, maximum 500 characters
- `completed` (bool): Status indicator, True for completed, False for pending

### Validation Rules
- ID must be a positive integer
- Title must not be empty or whitespace-only (after trimming)
- Title must be between 1 and 100 characters (after trimming)
- Description can be empty but limited to 500 characters
- Completed status must be a boolean value

### State Transitions
- Pending (completed=False) → Completed (completed=True) when marked complete
- Completed (completed=True) → Pending (completed=False) when marked incomplete

## Data Relationships
- No relationships between tasks; each task is independent

## Memory Storage Structure
- Tasks stored in a dictionary with ID as key and Task object as value
- Separate integer variable to track the next available ID