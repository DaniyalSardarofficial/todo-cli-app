import sys
from src.services.task_manager import TaskManager
import shlex


class TodoCLI:
    """
    Command-Line Interface for the Todo application.
    Supports both one-shot commands and interactive in-memory mode.
    """

    def __init__(self):
        self.task_manager = TaskManager()

    def run(self):
        """Run the CLI application."""
        if len(sys.argv) == 1:
            # No args → interactive mode
            self.interactive_loop()
            return

        # One-shot command mode
        self.dispatch(sys.argv[1:])

    # -------------------------
    # Interactive Mode
    # -------------------------
    def interactive_loop(self):
        print("Todo In-Memory Console Application")
        # Show commands immediately on startup
        self.show_help()
        print("Type 'help' to see commands again, 'exit' to quit.\n")

        while True:
            try:
                raw = input("> ").strip()
                if not raw:
                    continue

                if raw in ("exit", "quit"):
                    print("Goodbye!")
                    break

                args = shlex.split(raw)
                self.dispatch(args)

            except KeyboardInterrupt:
                print("\nGoodbye!")
                break

    # -------------------------
    # Command Dispatcher
    # -------------------------
    def dispatch(self, args):
        command = args[0]
        sys.argv = ["todo"] + args  # reuse existing handlers safely

        try:
            if command == "add":
                self.handle_add()
            elif command == "view":
                self.handle_view()
            elif command == "update":
                self.handle_update()
            elif command == "toggle":
                self.handle_toggle()
            elif command == "delete":
                self.handle_delete()
            elif command == "help":
                self.show_help()
            else:
                print(f"Error: Unknown command '{command}'")
                self.show_help()
        except Exception as e:
            print(str(e))

    # -------------------------
    # Command Handlers
    # -------------------------
    def handle_add(self):
        if len(sys.argv) < 3:
            print("Usage: add <title> [description]")
            return

        title = sys.argv[2]
        description = sys.argv[3] if len(sys.argv) > 3 else ""
        task_id = self.task_manager.add_task(title, description)
        print(f"Task added with ID: {task_id}")

    def handle_view(self):
        tasks = self.task_manager.get_all_tasks()
        if not tasks:
            print("No tasks found.")
            return

        print(f"{'ID':<4} {'Status':<10} {'Title':<30} {'Description'}")
        print("-" * 80)

        for task in tasks:
            status = "Completed" if task.completed else "Pending"
            print(f"{task.id:<4} {status:<10} {task.title:<30} {task.description}")

    def handle_update(self):
        if len(sys.argv) < 3:
            print("Usage: update <id> [title] [description]")
            return

        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("Task ID must be an integer")
            return

        title = sys.argv[3] if len(sys.argv) > 3 else None
        description = sys.argv[4] if len(sys.argv) > 4 else None

        if self.task_manager.update_task(task_id, title, description):
            print(f"Task {task_id} updated successfully")
        else:
            print(f"Task with ID {task_id} does not exist")

    def handle_toggle(self):
        if len(sys.argv) != 3:
            print("Usage: toggle <id>")
            return

        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("Task ID must be an integer")
            return

        if self.task_manager.toggle_task_status(task_id):
            task = self.task_manager.get_task(task_id)
            print(f"Task {task_id} marked as {'completed' if task.completed else 'pending'}")
        else:
            print(f"Task with ID {task_id} does not exist")

    def handle_delete(self):
        if len(sys.argv) != 3:
            print("Usage: delete <id>")
            return

        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("Task ID must be an integer")
            return

        if self.task_manager.delete_task(task_id):
            print(f"Task {task_id} deleted successfully")
        else:
            print(f"Task with ID {task_id} does not exist")

    def show_help(self):
        print("\nCommands:")
        print("  add <title> [description]   - Add a new task")
        print("  view                        - View all tasks")
        print("  update <id> [title] [desc]  - Update a task")
        print("  toggle <id>                 - Toggle task status")
        print("  delete <id>                 - Delete a task")
        print("  help                        - Show this help menu")
        print("  exit                        - Exit the application\n")


def main():
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()

