"""Todo Service - Business logic for todo operations."""

from src.models.todo import Todo
from src.repository.todo_repository import TodoRepository
from src.utils.validators import validate_description, validate_id


class TodoService:
    """Service layer for Todo operations.

    Implements business logic, validation, and orchestrates repository calls.
    """

    def __init__(self, repository: TodoRepository | None = None) -> None:
        """Initialize service with optional repository.

        Args:
            repository: TodoRepository instance. Creates new one if not provided.
        """
        self._repository = repository or TodoRepository()

    def add_todo(self, description: str) -> tuple[Todo | None, str | None]:
        """Add a new todo item.

        Args:
            description: The todo description.

        Returns:
            Tuple of (created_todo, None) on success,
            or (None, error_message) on failure.
        """
        validated_desc, error = validate_description(description)
        if error:
            return None, error

        todo = self._repository.create(validated_desc)
        return todo, None

    def view_all(self) -> list[Todo]:
        """Get all todos.

        Returns:
            List of all Todo items.
        """
        return self._repository.get_all()

    def complete_todo(self, todo_id: int) -> tuple[Todo | None, str | None]:
        """Mark a todo as complete.

        Args:
            todo_id: The ID of the todo to complete.

        Returns:
            Tuple of (updated_todo, None) on success,
            (None, error_message) on failure,
            or (existing_todo, info_message) if already complete.
        """
        existing = self._repository.get_by_id(todo_id)
        if existing is None:
            return None, f"Todo with ID {todo_id} not found."

        if existing.completed:
            return existing, f"Todo with ID {todo_id} is already complete."

        updated = self._repository.mark_complete(todo_id)
        return updated, None

    def update_todo(self, todo_id: int, description: str) -> tuple[Todo | None, str | None]:
        """Update a todo's description.

        Args:
            todo_id: The ID of the todo to update.
            description: The new description.

        Returns:
            Tuple of (updated_todo, None) on success,
            or (None, error_message) on failure.
        """
        validated_desc, error = validate_description(description)
        if error:
            return None, error

        existing = self._repository.get_by_id(todo_id)
        if existing is None:
            return None, f"Todo with ID {todo_id} not found."

        updated = self._repository.update(todo_id, validated_desc)
        return updated, None

    def delete_todo(self, todo_id: int) -> tuple[bool, str | None]:
        """Delete a todo.

        Args:
            todo_id: The ID of the todo to delete.

        Returns:
            Tuple of (True, None) on success,
            or (False, error_message) on failure.
        """
        existing = self._repository.get_by_id(todo_id)
        if existing is None:
            return False, f"Todo with ID {todo_id} not found."

        self._repository.delete(todo_id)
        return True, None
