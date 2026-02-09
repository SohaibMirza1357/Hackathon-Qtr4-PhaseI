"""Main entry point for the Todo App."""

from src.services.todo_service import TodoService
from src.cli.menu import run_menu


def main() -> None:
    """Initialize and run the Todo application."""
    service = TodoService()
    run_menu(service)


if __name__ == "__main__":
    main()
