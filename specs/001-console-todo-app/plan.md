# Implementation Plan: In-Memory Python Console Todo App

**Branch**: `001-console-todo-app` | **Date**: 2026-02-07 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-console-todo-app/spec.md`

## Summary

Build a beginner-friendly command-line Todo application in Python 3.13+ with in-memory storage. The application provides Add, View, Update, Delete, and Mark Complete operations through a text-based menu interface. Architecture follows clean separation with domain model, repository, service, and CLI layers.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (standard library only)
**Package Manager**: UV
**Storage**: In-memory (Python list/dict)
**Testing**: pytest
**Target Platform**: Cross-platform console (Windows, macOS, Linux)
**Project Type**: Single project (console application)
**Performance Goals**: Menu display < 2 seconds, operations < 10 seconds perceived
**Constraints**: No external dependencies, no persistence, single-user, offline-only
**Scale/Scope**: Single session, <1000 todos in memory (practical limit)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Evidence |
|-----------|--------|----------|
| **I. Progressive Enhancement** | PASS | Phase I foundation with no Phase II dependencies |
| **II. Clean Architecture** | PASS | Layered structure: models → repository → service → CLI |
| **III. Deterministic Behavior** | PASS | All operations produce predictable, reproducible results |
| **IV. Phase Independence** | PASS | Runs fully offline with no external dependencies |
| **V. Configuration Over Hardcoding** | PASS | No secrets/credentials needed; constants documented |
| **VI. Documentation as Deliverable** | PASS | README, quickstart, and inline docs planned |

**Phase I Constraints Check**:
| Constraint | Status | Evidence |
|------------|--------|----------|
| Language: Python 3.10+ | PASS | Using Python 3.13+ |
| Storage: Runtime memory only | PASS | In-memory list/dict only |
| Interface: Console-based | PASS | Text menu with stdin/stdout |
| Execution: Single-user, single-process | PASS | No concurrency or multi-user |
| Focus: Core Todo CRUD | PASS | Add, View, Update, Delete, Complete |

**Constitution Gate**: PASS - All principles and Phase I constraints satisfied.

## Project Structure

### Documentation (this feature)

```text
specs/001-console-todo-app/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output (CLI contract)
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
src/
├── __init__.py
├── main.py              # Entry point: CLI loop and command routing
├── models/
│   ├── __init__.py
│   └── todo.py          # Todo dataclass (id, description, completed)
├── repository/
│   ├── __init__.py
│   └── todo_repository.py  # In-memory list-based storage
├── services/
│   ├── __init__.py
│   └── todo_service.py  # Business logic (CRUD operations)
├── cli/
│   ├── __init__.py
│   ├── menu.py          # Menu display and command routing
│   ├── handlers.py      # Individual command handlers
│   └── formatters.py    # Output formatting
└── utils/
    ├── __init__.py
    └── validators.py    # Input validation helpers

tests/
├── __init__.py
├── unit/
│   ├── __init__.py
│   ├── test_todo_model.py
│   ├── test_todo_repository.py
│   ├── test_todo_service.py
│   └── test_validators.py
└── integration/
    ├── __init__.py
    └── test_cli_workflow.py

pyproject.toml           # UV project configuration
README.md                # Setup and usage instructions
```

**Structure Decision**: Single project layout with layered architecture. Chosen for beginner clarity - each layer has a clear responsibility and can be understood independently.

## Architecture Overview

```text
┌─────────────────────────────────────────────────────────┐
│                      CLI Layer                          │
│  ┌─────────┐  ┌──────────┐  ┌────────────┐             │
│  │  Menu   │  │ Handlers │  │ Formatters │             │
│  └────┬────┘  └────┬─────┘  └─────┬──────┘             │
│       │            │              │                     │
│       └────────────┼──────────────┘                     │
│                    ▼                                    │
├─────────────────────────────────────────────────────────┤
│                   Service Layer                         │
│  ┌─────────────────────────────────────────────────┐   │
│  │                TodoService                       │   │
│  │  add() | view_all() | update() | delete() |     │   │
│  │  mark_complete()                                 │   │
│  └────────────────────┬────────────────────────────┘   │
│                       ▼                                 │
├─────────────────────────────────────────────────────────┤
│                 Repository Layer                        │
│  ┌─────────────────────────────────────────────────┐   │
│  │              TodoRepository                      │   │
│  │  create() | get_all() | get_by_id() | update()  │   │
│  │  delete()                                        │   │
│  └────────────────────┬────────────────────────────┘   │
│                       ▼                                 │
├─────────────────────────────────────────────────────────┤
│                   Model Layer                           │
│  ┌─────────────────────────────────────────────────┐   │
│  │                    Todo                          │   │
│  │  id: int | description: str | completed: bool   │   │
│  └─────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────┘
```

## Component Design

### 1. Model Layer (`src/models/todo.py`)

**Responsibility**: Define the Todo domain entity as an immutable data structure.

```python
@dataclass
class Todo:
    id: int
    description: str
    completed: bool = False
```

**Design Decisions**:
- Use `@dataclass` for clarity and reduced boilerplate
- `completed` defaults to `False` for new items
- Immutable by convention (updates create new instances in service layer)

### 2. Repository Layer (`src/repository/todo_repository.py`)

**Responsibility**: Abstract data storage operations. Provides CRUD interface over in-memory list.

**Interface**:
| Method | Input | Output | Description |
|--------|-------|--------|-------------|
| `create(description)` | `str` | `Todo` | Create new todo, assign ID |
| `get_all()` | - | `list[Todo]` | Return all todos |
| `get_by_id(id)` | `int` | `Todo \| None` | Find by ID or None |
| `update(id, description)` | `int, str` | `Todo \| None` | Update description |
| `delete(id)` | `int` | `bool` | Delete by ID, return success |
| `mark_complete(id)` | `int` | `Todo \| None` | Set completed=True |

**Design Decisions**:
- Sequential ID generation starting from 1, never reused
- Return `None` for not-found cases (let service handle errors)
- Internal storage: `list[Todo]` for simplicity

### 3. Service Layer (`src/services/todo_service.py`)

**Responsibility**: Implement business logic, validation, and orchestrate repository calls.

**Interface**:
| Method | Input | Output | Description |
|--------|-------|--------|-------------|
| `add_todo(description)` | `str` | `Result[Todo, str]` | Validate + create |
| `view_all()` | - | `list[Todo]` | Get all todos |
| `update_todo(id, description)` | `int, str` | `Result[Todo, str]` | Validate + update |
| `delete_todo(id)` | `int` | `Result[bool, str]` | Delete by ID |
| `complete_todo(id)` | `int` | `Result[Todo, str]` | Mark as complete |

**Design Decisions**:
- Use Result pattern (tuple of success/error) for clear error handling
- Validate description length (max 500 chars) and non-empty
- Validate ID is positive integer before repository call

### 4. CLI Layer (`src/cli/`)

**Responsibility**: User interaction, menu display, input parsing, output formatting.

**Components**:
- `menu.py`: Main loop, display menu, route commands
- `handlers.py`: Individual command handlers (add, view, update, delete, complete, exit)
- `formatters.py`: Format todo items for display, format error/success messages

**Menu Structure**:
```text
=== Todo App ===
1. Add todo
2. View all todos
3. Mark todo complete
4. Update todo
5. Delete todo
6. Exit

Enter choice (1-6):
```

**Design Decisions**:
- Numeric menu choices for simplicity
- Clear prompts for each input
- Graceful handling of invalid input (re-prompt, don't crash)
- KeyboardInterrupt (Ctrl+C) handled for clean exit

### 5. Utilities (`src/utils/validators.py`)

**Responsibility**: Reusable validation functions.

**Functions**:
| Function | Input | Output | Description |
|----------|-------|--------|-------------|
| `validate_description(desc)` | `str` | `Result[str, str]` | Check non-empty, max 500 chars |
| `validate_id(id_str)` | `str` | `Result[int, str]` | Parse and validate positive int |
| `validate_menu_choice(choice, max)` | `str, int` | `Result[int, str]` | Validate menu selection |

## Complexity Tracking

> No Constitution Check violations. No justifications required.

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| N/A | N/A | N/A |

## Risk Analysis

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Description truncation confuses users | Low | Low | Warn if > 500 chars before truncating |
| User enters invalid input repeatedly | Medium | Low | Clear error messages, re-prompt loop |
| Ctrl+C during input crashes app | Low | Medium | Wrap main loop in try/except KeyboardInterrupt |
| Large number of todos slows display | Low | Low | Pagination not in scope; document practical limit |

## Dependencies

**Runtime Dependencies**: None (Python standard library only)

**Development Dependencies**:
- pytest (testing)
- pytest-cov (coverage reporting, optional)

## Next Steps

1. Run `/sp.tasks` to generate actionable implementation tasks
2. Tasks will follow priority order: P1 (Add, View) → P2 (Complete) → P3 (Update, Delete)
3. Each task will include test cases derived from acceptance scenarios
