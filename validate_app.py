#!/usr/bin/env python3
"""
Quick validation script for the Todo In-Memory Console Application.

This script tests all core functionality as per the quickstart guide.
"""
from src.cli.main import TodoCLI
import sys
from io import StringIO
from unittest.mock import patch


def run_validation():
    """Run validation tests for all core functionality."""
    print("Running validation for Todo In-Memory Console Application...")

    cli = TodoCLI()

    # Test 1: Adding a new task
    print("\n1. Testing add command...")
    
    # Capture output for add command
    captured_output = StringIO()
    with patch("sys.stdout", captured_output):
        # Simulate: todo add "Buy groceries" "Milk, bread, eggs"
        sys.argv = ["todo", "add", "Buy groceries", "Milk, bread, eggs"]
        cli.handle_add()

    output = captured_output.getvalue().strip()
    print(f"Add command output: {output}")
    assert output.startswith("Task added with ID:"), f"Expected success message, got: {output}"
    print("[PASS] Add command works")

    # Get the task ID from the add command output
    added_task_id = int(output.split()[-1])

    # Test 2: Viewing tasks
    print("\n2. Testing view command...")
    captured_output = StringIO()
    with patch("sys.stdout", captured_output):
        # Reset sys.argv to simulate a fresh command
        sys.argv = ["todo", "view"]
        cli.handle_view()

    output = captured_output.getvalue().strip()
    print(f"View command output:\n{output}")
    assert "Buy groceries" in output, f"Expected task title in output, got: {output}"
    print("[PASS] View command works")

    # Test 3: Updating a task
    print("\n3. Testing update command...")
    captured_output = StringIO()
    with patch("sys.stdout", captured_output):
        # Simulate: todo update 1 "Buy groceries (done)" "Milk, bread, eggs, fruit"
        sys.argv = ["todo", "update", str(added_task_id), "Buy groceries (done)", "Milk, bread, eggs, fruit"]
        cli.handle_update()

    output = captured_output.getvalue().strip()
    print(f"Update command output: {output}")
    expected = f"Task {added_task_id} updated successfully"
    assert output == expected, f"Expected '{expected}', got: {output}"
    print("[PASS] Update command works")

    # Verify update worked
    updated_task = cli.task_manager.get_task(added_task_id)
    assert updated_task.title == "Buy groceries (done)", "Task title not updated correctly"
    print("[PASS] Task was updated correctly")

    # Test 4: Toggle task status
    print("\n4. Testing toggle command...")
    captured_output = StringIO()
    with patch("sys.stdout", captured_output):
        # Simulate: todo toggle 1
        sys.argv = ["todo", "toggle", str(added_task_id)]
        cli.handle_toggle()

    output = captured_output.getvalue().strip()
    print(f"Toggle command output: {output}")
    assert f"Task {added_task_id} marked as completed" in output, f"Expected completed message, got: {output}"
    print("[PASS] Toggle command works")

    # Verify toggle worked
    toggled_task = cli.task_manager.get_task(added_task_id)
    assert toggled_task.completed, "Task status not toggled to completed"
    print("[PASS] Task status was toggled to completed")

    # Toggle back to pending
    captured_output = StringIO()
    with patch("sys.stdout", captured_output):
        sys.argv = ["todo", "toggle", str(added_task_id)]
        cli.handle_toggle()
    assert cli.task_manager.get_task(added_task_id).completed == False, "Task status not toggled back to pending"

    # Test 5: Delete task
    print("\n5. Testing delete command...")
    captured_output = StringIO()
    with patch("sys.stdout", captured_output):
        # Simulate: todo delete 1
        sys.argv = ["todo", "delete", str(added_task_id)]
        cli.handle_delete()

    output = captured_output.getvalue().strip()
    print(f"Delete command output: {output}")
    expected = f"Task {added_task_id} deleted successfully"
    assert output == expected, f"Expected '{expected}', got: {output}"
    print("[PASS] Delete command works")

    # Verify deletion
    deleted_task = cli.task_manager.get_task(added_task_id)
    assert deleted_task is None, "Task was not deleted"
    print("[PASS] Task was deleted successfully")

    # Verify task list is empty after deletion
    captured_output = StringIO()
    with patch("sys.stdout", captured_output):
        sys.argv = ["todo", "view"]
        cli.handle_view()

    output = captured_output.getvalue().strip()
    assert output == "No tasks found.", f"Expected empty list message, got: {output}"
    print("[PASS] Task list is empty after deletion")

    print("\n[SUCCESS] All validation tests passed!")
    print("The Todo In-Memory Console Application is working correctly.")


if __name__ == "__main__":
    run_validation()