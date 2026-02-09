"""Todo Repository - In-memory storage for todo items."""

from src.models.todo import Todo


class TodoRepository:
    """In-memory repository for Todo items.

    Provides CRUD operations over an in-memory list.
    IDs are sequential starting from 1 and never reused.
    """

    def __init__(self) -> None:
        """Initialize empty repository."""
        self._todos: list[Todo] = []
        self._next_id: int = 1

    def create(self, description: str) -> Todo:
        """Create a new todo with auto-generated ID.

        Args:
            description: The todo description.

        Returns:
            The created Todo with assigned ID.
        """
        todo = Todo(id=self._next_id, description=description.strip())
        self._todos.append(todo)
        self._next_id += 1
        return todo

    def get_all(self) -> list[Todo]:
        """Get all todos.

        Returns:
            List of all Todo items.
        """
        return list(self._todos)

    def get_by_id(self, todo_id: int) -> Todo | None:
        """Find a todo by ID.

        Args:
            todo_id: The ID to search for.

        Returns:
            The Todo if found, None otherwise.
        """
        for todo in self._todos:
            if todo.id == todo_id:
                return todo
        return None

    def update(self, todo_id: int, description: str) -> Todo | None:
        """Update a todo's description.

        Args:
            todo_id: The ID of the todo to update.
            description: The new description.

        Returns:
            The updated Todo if found, None otherwise.
        """
        for i, todo in enumerate(self._todos):
            if todo.id == todo_id:
                updated_todo = Todo(
                    id=todo.id,
                    description=description.strip(),
                    completed=todo.completed
                )
                self._todos[i] = updated_todo
                return updated_todo
        return None

    def delete(self, todo_id: int) -> bool:
        """Delete a todo by ID.

        Args:
            todo_id: The ID of the todo to delete.

        Returns:
            True if deleted, False if not found.
        """
        for i, todo in enumerate(self._todos):
            if todo.id == todo_id:
                del self._todos[i]
                return True
        return False

    def mark_complete(self, todo_id: int) -> Todo | None:
        """Mark a todo as complete.

        Args:
            todo_id: The ID of the todo to mark complete.

        Returns:
            The updated Todo if found, None otherwise.
        """
        for i, todo in enumerate(self._todos):
            if todo.id == todo_id:
                completed_todo = Todo(
                    id=todo.id,
                    description=todo.description,
                    completed=True
                )
                self._todos[i] = completed_todo
                return completed_todo
        return None
