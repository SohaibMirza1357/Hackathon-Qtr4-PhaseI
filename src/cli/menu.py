"""Menu - Main menu display and command routing."""

from src.services.todo_service import TodoService
from src.cli.handlers import Handlers
from src.utils.validators import validate_menu_choice
from src.cli.formatters import format_error


MENU_TEXT = """
=== Todo App ===
1. Add todo
2. View all todos
3. Mark todo complete
4. Update todo
5. Delete todo
6. Exit

Enter choice (1-6): """


def display_menu() -> None:
    """Display the main menu."""
    print(MENU_TEXT, end="")


def run_menu(service: TodoService) -> None:
    """Run the main menu loop.

    Args:
        service: The TodoService instance to use for operations.
    """
    handlers = Handlers(service)

    while True:
        try:
            display_menu()
            choice = input()

            parsed_choice, error = validate_menu_choice(choice, 6)
            if error:
                print(format_error(error))
                continue

            # Route to appropriate handler
            if parsed_choice == 1:
                handlers.handle_add()
            elif parsed_choice == 2:
                handlers.handle_view()
            elif parsed_choice == 3:
                handlers.handle_complete()
            elif parsed_choice == 4:
                handlers.handle_update()
            elif parsed_choice == 5:
                handlers.handle_delete()
            elif parsed_choice == 6:
                handlers.handle_exit()
                break

        except KeyboardInterrupt:
            print("\n\nInterrupted. Goodbye!")
            break
        except EOFError:
            print("\n\nGoodbye!")
            break
