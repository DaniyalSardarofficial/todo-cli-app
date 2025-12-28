# CLI API Contract: Todo In-Memory Console Application

## Command Structure
The application follows the pattern: `todo [command] [arguments]`

## Commands

### Add Task
- **Command:** `todo add [title] [description]`
- **Arguments:**
  - `title` (required): String with 1-100 characters
  - `description` (optional): String with 0-500 characters
- **Success Response:** Task created with new ID
- **Error Responses:**
  - If title is empty: "Error: Task title cannot be empty"
  - If title exceeds 100 chars: "Error: Task title exceeds 100 character limit"
  - If description exceeds 500 chars: "Error: Task description exceeds 500 character limit"

### View Tasks
- **Command:** `todo view`
- **Arguments:** None
- **Success Response:** Table of all tasks with ID, Title, Description, Status
- **Error Responses:** None (shows empty list if no tasks)

### Update Task
- **Command:** `todo update [id] [title?] [description?]`
- **Arguments:**
  - `id` (required): Integer ID of the task to update
  - `title` (optional): New title with 1-100 characters
  - `description` (optional): New description with 0-500 characters
- **Success Response:** Task updated successfully
- **Error Responses:**
  - If ID doesn't exist: "Error: Task with ID X does not exist"
  - If title exceeds 100 chars: "Error: Task title exceeds 100 character limit"
  - If description exceeds 500 chars: "Error: Task description exceeds 500 character limit"

### Toggle Task Status
- **Command:** `todo toggle [id]`
- **Arguments:**
  - `id` (required): Integer ID of the task to toggle
- **Success Response:** Task status toggled successfully
- **Error Responses:**
  - If ID doesn't exist: "Error: Task with ID X does not exist"

### Delete Task
- **Command:** `todo delete [id]`
- **Arguments:**
  - `id` (required): Integer ID of the task to delete
- **Success Response:** Task deleted successfully
- **Error Responses:**
  - If ID doesn't exist: "Error: Task with ID X does not exist"