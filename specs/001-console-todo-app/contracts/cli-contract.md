# CLI Contract: In-Memory Python Console Todo App

**Feature**: 001-console-todo-app
**Date**: 2026-02-07
**Version**: 1.0.0

## Overview

This document defines the command-line interface contract for the Todo application. Since this is a console application (not an API), the contract specifies menu options, prompts, and expected outputs.

## Menu Interface

### Main Menu

**Display**:
```text
=== Todo App ===
1. Add todo
2. View all todos
3. Mark todo complete
4. Update todo
5. Delete todo
6. Exit

Enter choice (1-6): _
```

**Valid Inputs**: `1`, `2`, `3`, `4`, `5`, `6`

**Invalid Input Response**:
```text
Error: Invalid choice. Please enter a number between 1 and 6.
```

## Command Contracts

### 1. Add Todo

**Trigger**: User enters `1` at main menu

**Prompt**:
```text
Enter todo description: _
```

**Success Output** (description = "Buy groceries"):
```text
Todo added successfully!
ID: 1 | [ ] Buy groceries
```

**Error Outputs**:
| Condition | Output |
|-----------|--------|
| Empty description | `Error: Description cannot be empty.` |
| Description > 500 chars | `Error: Description cannot exceed 500 characters.` |

**Returns to**: Main menu

---

### 2. View All Todos

**Trigger**: User enters `2` at main menu

**Output (with items)**:
```text
=== Your Todos ===
ID: 1 | [x] Buy groceries
ID: 2 | [ ] Call mom
ID: 3 | [ ] Finish project
```

**Output (empty list)**:
```text
No todos yet. Add one to get started!
```

**Returns to**: Main menu

---

### 3. Mark Todo Complete

**Trigger**: User enters `3` at main menu

**Prompt**:
```text
Enter todo ID to mark complete: _
```

**Success Output** (ID = 2):
```text
Todo marked complete!
ID: 2 | [x] Call mom
```

**Error Outputs**:
| Condition | Output |
|-----------|--------|
| Invalid ID format | `Error: Please enter a valid number.` |
| ID not found | `Error: Todo with ID 99 not found.` |
| Already complete | `Todo with ID 1 is already complete.` |

**Returns to**: Main menu

---

### 4. Update Todo

**Trigger**: User enters `4` at main menu

**Prompts**:
```text
Enter todo ID to update: _
Enter new description: _
```

**Success Output**:
```text
Todo updated successfully!
ID: 1 | [ ] Buy organic groceries
```

**Error Outputs**:
| Condition | Output |
|-----------|--------|
| Invalid ID format | `Error: Please enter a valid number.` |
| ID not found | `Error: Todo with ID 50 not found.` |
| Empty description | `Error: Description cannot be empty.` |
| Description > 500 chars | `Error: Description cannot exceed 500 characters.` |

**Returns to**: Main menu

---

### 5. Delete Todo

**Trigger**: User enters `5` at main menu

**Prompt**:
```text
Enter todo ID to delete: _
```

**Success Output**:
```text
Todo deleted successfully!
```

**Error Outputs**:
| Condition | Output |
|-----------|--------|
| Invalid ID format | `Error: Please enter a valid number.` |
| ID not found | `Error: Todo with ID 25 not found.` |

**Returns to**: Main menu

---

### 6. Exit

**Trigger**: User enters `6` at main menu

**Output**:
```text
Goodbye!
```

**Behavior**: Application terminates with exit code 0

---

## Special Handling

### Keyboard Interrupt (Ctrl+C)

**Behavior**: Graceful exit

**Output**:
```text

Interrupted. Goodbye!
```

**Exit Code**: 0

### EOF (Ctrl+D on Unix, Ctrl+Z on Windows)

**Behavior**: Graceful exit

**Output**:
```text

Goodbye!
```

**Exit Code**: 0

## Display Format Specification

### Todo Item Format

```text
ID: {id} | [{status}] {description}
```

Where:
- `{id}`: Integer, left-aligned
- `{status}`: `x` if completed, space if incomplete
- `{description}`: String, as entered (trimmed of leading/trailing whitespace)

### Examples

```text
ID: 1 | [ ] Buy groceries
ID: 2 | [x] Call mom
ID: 10 | [ ] A longer task description that demonstrates formatting
```

## Versioning

This contract follows semantic versioning:
- **MAJOR**: Breaking changes to prompts or output format
- **MINOR**: New commands or optional output additions
- **PATCH**: Clarifications or typo fixes
