# Data Model: In-Memory Python Console Todo App

**Feature**: 001-console-todo-app
**Date**: 2026-02-07
**Status**: Complete

## Entities

### Todo

A single task item tracked by the application.

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `id` | `int` | Yes | Auto-generated | Unique identifier, sequential starting from 1 |
| `description` | `str` | Yes | - | Task description (1-500 characters) |
| `completed` | `bool` | Yes | `False` | Completion status |

**Validation Rules**:
- `id`: Positive integer, auto-assigned, never reused within session
- `description`: Non-empty string, max 500 characters, all printable characters allowed
- `completed`: Boolean, defaults to `False` on creation

**State Transitions**:
```text
┌─────────────┐     mark_complete()     ┌─────────────┐
│  Incomplete │ ───────────────────────▶│  Complete   │
│ (completed  │                         │ (completed  │
│  = False)   │                         │  = True)    │
└─────────────┘                         └─────────────┘
       │                                       │
       │           delete()                    │
       └───────────────────┬───────────────────┘
                           ▼
                    ┌─────────────┐
                    │   Deleted   │
                    │ (removed    │
                    │  from list) │
                    └─────────────┘
```

**Notes**:
- No "uncomplete" operation defined (out of scope per spec)
- Deletion is permanent within session (no soft delete)
- IDs are never reassigned after deletion

## Python Implementation

```python
from dataclasses import dataclass

@dataclass
class Todo:
    """A single todo item with unique ID, description, and completion status."""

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
```

## Storage Model

### TodoRepository (In-Memory)

| Attribute | Type | Description |
|-----------|------|-------------|
| `_todos` | `list[Todo]` | Internal storage of all todos |
| `_next_id` | `int` | Counter for ID generation, starts at 1 |

**Invariants**:
- All todo IDs in `_todos` are unique
- `_next_id` is always greater than any existing ID
- `_next_id` never decrements (IDs never reused)

## Relationships

This is a single-entity model with no relationships. Future phases may introduce:
- User → Todo (one-to-many) in Phase II
- Category → Todo (many-to-many) if categorization added

## Example Data

```python
# After adding 3 todos and completing one:
todos = [
    Todo(id=1, description="Buy groceries", completed=True),
    Todo(id=2, description="Call mom", completed=False),
    Todo(id=3, description="Finish project", completed=False),
]
```

## Display Format

When rendering todos for the user:

```text
ID: 1 | [x] Buy groceries
ID: 2 | [ ] Call mom
ID: 3 | [ ] Finish project
```

- `[x]` indicates completed
- `[ ]` indicates incomplete
