"""Todo model - Domain entity for a single todo item."""

from dataclasses import dataclass


@dataclass
class Todo:
    """A single todo item with unique ID, description, and completion status.

    Attributes:
        id: Unique identifier, sequential starting from 1.
        description: Task description (1-500 characters).
        completed: Completion status, defaults to False.
    """

    id: int
    description: str
    completed: bool = False

    def __post_init__(self) -> None:
        """Validate fields after initialization."""
        if self.id < 1:
            raise ValueError("ID must be a positive integer")
        if not self.description or not self.description.strip():
            raise ValueError("Description cannot be empty")
        if len(self.description) > 500:
            raise ValueError("Description cannot exceed 500 characters")
