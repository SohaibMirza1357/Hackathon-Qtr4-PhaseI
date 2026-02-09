# Quickstart: In-Memory Python Console Todo App

**Feature**: 001-console-todo-app
**Date**: 2026-02-07

## Prerequisites

- Python 3.13 or higher
- UV package manager ([install instructions](https://docs.astral.sh/uv/getting-started/installation/))

## Setup

### 1. Clone and Navigate

```bash
cd /path/to/project
```

### 2. Create Virtual Environment with UV

```bash
uv venv
```

### 3. Activate Environment

**Windows (PowerShell)**:
```powershell
.venv\Scripts\Activate.ps1
```

**Windows (CMD)**:
```cmd
.venv\Scripts\activate.bat
```

**macOS/Linux**:
```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
uv pip install -e .
```

Or for development (with test dependencies):
```bash
uv pip install -e ".[dev]"
```

## Running the Application

```bash
python -m src.main
```

Or if installed as a package:
```bash
todo-app
```

## Example Session

```text
=== Todo App ===
1. Add todo
2. View all todos
3. Mark todo complete
4. Update todo
5. Delete todo
6. Exit

Enter choice (1-6): 1
Enter todo description: Buy groceries
Todo added successfully!
ID: 1 | [ ] Buy groceries

Enter choice (1-6): 1
Enter todo description: Call mom
Todo added successfully!
ID: 2 | [ ] Call mom

Enter choice (1-6): 2
=== Your Todos ===
ID: 1 | [ ] Buy groceries
ID: 2 | [ ] Call mom

Enter choice (1-6): 3
Enter todo ID to mark complete: 1
Todo marked complete!
ID: 1 | [x] Buy groceries

Enter choice (1-6): 2
=== Your Todos ===
ID: 1 | [x] Buy groceries
ID: 2 | [ ] Call mom

Enter choice (1-6): 6
Goodbye!
```

## Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src

# Run specific test file
pytest tests/unit/test_todo_service.py

# Run with verbose output
pytest -v
```

## Project Structure

```text
src/
├── main.py              # Entry point
├── models/todo.py       # Todo dataclass
├── repository/          # Data storage
├── services/            # Business logic
├── cli/                 # User interface
└── utils/               # Validation helpers

tests/
├── unit/                # Unit tests
└── integration/         # Integration tests
```

## Common Issues

### "Python not found"

Ensure Python 3.13+ is installed and in your PATH:
```bash
python --version
```

### "UV not found"

Install UV following [official instructions](https://docs.astral.sh/uv/getting-started/installation/).

### Tests fail with import errors

Ensure you've installed the package in development mode:
```bash
uv pip install -e ".[dev]"
```

## Next Steps

- Review [spec.md](./spec.md) for full requirements
- Review [plan.md](./plan.md) for architecture details
- Run `/sp.tasks` to generate implementation tasks
