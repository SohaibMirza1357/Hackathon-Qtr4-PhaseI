"""Formatters - Output formatting functions for CLI display."""

from src.models.todo import Todo


def format_todo(todo: Todo) -> str:
    """Format a single todo for display.

    Args:
        todo: The Todo item to format.

    Returns:
        Formatted string like "ID: 1 - Buy groceries" or "ID: 1 - Buy groceries [completed]"
    """
    if todo.completed:
        return f"ID: {todo.id} - {todo.description} [completed]"
    return f"ID: {todo.id} - {todo.description}"


def format_error(message: str) -> str:
    """Format an error message for display.

    Args:
        message: The error message.

    Returns:
        Formatted error string with "Error: " prefix.
    """
    return f"Error: {message}"


def format_success(message: str) -> str:
    """Format a success message for display.

    Args:
        message: The success message.

    Returns:
        The message as-is (success messages don't need a prefix).
    """
    return message
