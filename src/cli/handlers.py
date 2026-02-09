"""Handlers - CLI command handlers for each menu option."""

from src.services.todo_service import TodoService
from src.cli.formatters import format_todo, format_error, format_success
from src.utils.validators import validate_id


class Handlers:
    """Command handlers for the Todo CLI.

    Each method handles one menu option, prompting for input as needed,
    calling the service, and displaying the result.
    """

    def __init__(self, service: TodoService) -> None:
        """Initialize handlers with service.

        Args:
            service: The TodoService instance to use.
        """
        self._service = service

    def handle_add(self) -> None:
        """Handle the Add todo command (menu option 1)."""
        print("Enter todo description: ", end="")
        description = input()

        todo, error = self._service.add_todo(description)

        if error:
            print(format_error(error))
        else:
            print(format_success("Todo added successfully!"))
            print(format_todo(todo))

    def handle_view(self) -> None:
        """Handle the View all todos command (menu option 2)."""
        todos = self._service.view_all()

        if not todos:
            print("No todos yet. Add one to get started!")
        else:
            print("=== Your Todos ===")
            for todo in todos:
                print(format_todo(todo))

    def handle_complete(self) -> None:
        """Handle the Mark todo complete command (menu option 3)."""
        print("Enter todo ID to mark complete: ", end="")
        id_input = input()

        parsed_id, id_error = validate_id(id_input)
        if id_error:
            print(format_error(id_error))
            return

        todo, message = self._service.complete_todo(parsed_id)

        if todo is None:
            # Error case - todo not found
            print(format_error(message))
        elif message:
            # Already complete case - info message
            print(message)
        else:
            # Success case
            print(format_success("Todo marked complete!"))
            print(format_todo(todo))

    def handle_update(self) -> None:
        """Handle the Update todo command (menu option 4)."""
        print("Enter todo ID to update: ", end="")
        id_input = input()

        parsed_id, id_error = validate_id(id_input)
        if id_error:
            print(format_error(id_error))
            return

        print("Enter new description: ", end="")
        description = input()

        todo, error = self._service.update_todo(parsed_id, description)

        if error:
            print(format_error(error))
        else:
            print(format_success("Todo updated successfully!"))
            print(format_todo(todo))

    def handle_delete(self) -> None:
        """Handle the Delete todo command (menu option 5)."""
        print("Enter todo ID to delete: ", end="")
        id_input = input()

        parsed_id, id_error = validate_id(id_input)
        if id_error:
            print(format_error(id_error))
            return

        success, error = self._service.delete_todo(parsed_id)

        if error:
            print(format_error(error))
        else:
            print(format_success("Todo deleted successfully!"))

    def handle_exit(self) -> None:
        """Handle the Exit command (menu option 6)."""
        print("Goodbye!")
