# Research: In-Memory Python Console Todo App

**Feature**: 001-console-todo-app
**Date**: 2026-02-07
**Status**: Complete

## Summary

This document captures research decisions for Phase I implementation. Given the simplicity of the requirements and use of Python standard library only, no external research was required.

## Decisions

### 1. Data Model Representation

**Decision**: Use Python `@dataclass` for the Todo entity

**Rationale**:
- Built into Python 3.7+ (available in 3.13+)
- Provides automatic `__init__`, `__repr__`, `__eq__`
- Clean, readable syntax ideal for beginners
- Type hints included by default

**Alternatives Considered**:
| Alternative | Rejected Because |
|-------------|------------------|
| Named tuple | Immutable, harder to update fields |
| Plain class | More boilerplate, less beginner-friendly |
| TypedDict | Dictionary-based, less intuitive for entity modeling |
| Pydantic | External dependency, violates Phase I constraints |

### 2. In-Memory Storage Structure

**Decision**: Use Python `list[Todo]` for storage

**Rationale**:
- Simple, intuitive for beginners
- Sufficient for expected scale (<1000 items)
- Easy iteration for view/search operations
- No external dependencies

**Alternatives Considered**:
| Alternative | Rejected Because |
|-------------|------------------|
| `dict[int, Todo]` | Faster lookup by ID but adds complexity; list is sufficient at this scale |
| SQLite in-memory | External dependency pattern, overkill for Phase I |

### 3. Error Handling Pattern

**Decision**: Use tuple-based Result pattern: `tuple[T | None, str | None]`

**Rationale**:
- Explicit success/error without exceptions for control flow
- Pattern familiar to beginners learning functional concepts
- No external dependencies (unlike `result` library)
- Clear contract: `(value, None)` for success, `(None, error_message)` for failure

**Alternatives Considered**:
| Alternative | Rejected Because |
|-------------|------------------|
| Exceptions only | Less explicit, harder to trace error paths |
| `result` library | External dependency |
| Optional with separate error check | Two return values cleaner than state checking |

### 4. CLI Input Method

**Decision**: Use Python built-in `input()` function

**Rationale**:
- Standard library, no dependencies
- Simple, synchronous interaction model
- Beginner-friendly, well-documented

**Alternatives Considered**:
| Alternative | Rejected Because |
|-------------|------------------|
| `click` library | External dependency |
| `argparse` | Better for command-line args, not interactive menus |
| `curses` | Complex, platform-dependent |

### 5. Testing Framework

**Decision**: Use `pytest`

**Rationale**:
- Industry standard for Python testing
- Simple syntax, minimal boilerplate
- Rich assertion introspection
- Widely documented, good for beginners to learn

**Alternatives Considered**:
| Alternative | Rejected Because |
|-------------|------------------|
| `unittest` | More verbose, class-based structure |
| `nose2` | Less common, smaller community |

### 6. Project Structure

**Decision**: Layered architecture with separate directories for models, repository, services, CLI, utils

**Rationale**:
- Follows Clean Architecture principles (Constitution II)
- Each layer has single responsibility
- Easy to navigate and understand
- Prepares for Phase II expansion (swap repository for database)

**Alternatives Considered**:
| Alternative | Rejected Because |
|-------------|------------------|
| Single file | Doesn't demonstrate modular structure |
| Feature-based structure | Overkill for single feature |

## Open Questions

None. All technical decisions are resolved for Phase I scope.

## References

- Python dataclasses: https://docs.python.org/3/library/dataclasses.html
- pytest documentation: https://docs.pytest.org/
- UV package manager: https://docs.astral.sh/uv/
