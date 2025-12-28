# Todo In-Memory Console Application

A command-line todo application that stores tasks in memory only.


**Author:** Daniyal  
**Built with:** SpecifyKit 

## Setup

1. Ensure Python 3.13+ is installed on your system
2. Clone the repository
3. Navigate to the project directory
4. Run the application using: `python -m src.cli.main`

## Features

• 	🚀 Fast and lightweight (no database required)
• 	📝 Add, view, update, toggle, and delete tasks easily
• 	🖥️ Interactive mode with built-in help menu
• 	🧹 Clean and minimal desig

## Usage

### Adding a Task
```
todo add "Task Title" "Task Description"
```

### Viewing All Tasks
```
todo view
```

### Updating a Task
```
todo update 1 "New Title" "New Description"
```
*Note: Only provide the fields you want to update; omit fields to keep current values*

### Marking Task Complete/Incomplete
```
todo toggle 1
```

### Deleting a Task
```
todo delete 1
```

## Example Workflow

1. Add a new task:
   ```
   todo add "Buy groceries" "Milk, bread, eggs"
   ```

2. View all tasks:
   ```
   todo view
   ```

3. Mark a task as complete:
   ```
   todo toggle 1
   ```

4. Update a task:
   ```
   todo update 1 "Buy groceries (done)" "Milk, bread, eggs, fruit"
   ```

5. Delete a task:
   ```
   todo delete 1
   ```