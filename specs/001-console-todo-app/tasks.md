# Tasks: In-Memory Python Console Todo App

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md, spec.md, data-model.md, contracts/cli-contract.md, research.md, quickstart.md

**Tests**: Not explicitly requested in specification. Test tasks omitted.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root (per plan.md)

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project directory structure per plan.md (src/, tests/, src/models/, src/repository/, src/services/, src/cli/, src/utils/)
- [x] T002 Create pyproject.toml with UV configuration for Python 3.13+
- [x] T003 [P] Create all `__init__.py` files for package structure
- [x] T004 [P] Create README.md with setup and usage instructions

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T005 Create Todo dataclass model in src/models/todo.py with id, description, completed fields and validation
- [x] T006 Create TodoRepository class in src/repository/todo_repository.py with _todos list and _next_id counter
- [x] T007 Create validation helpers in src/utils/validators.py (validate_description, validate_id, validate_menu_choice)
- [x] T008 Create formatters in src/cli/formatters.py (format_todo, format_error, format_success)
- [x] T009 Create menu display and main loop skeleton in src/cli/menu.py

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Add a Todo Item (Priority: P1) 🎯 MVP

**Goal**: Allow users to add new todo items with auto-generated IDs

**Independent Test**: Run app → Select "1. Add todo" → Enter "Buy groceries" → Confirm item created with ID 1

### Implementation for User Story 1

- [x] T010 [US1] Implement repository.create(description) method in src/repository/todo_repository.py - creates Todo with next sequential ID
- [x] T011 [US1] Implement TodoService.add_todo(description) method in src/services/todo_service.py - validates and calls repository
- [x] T012 [US1] Implement add handler in src/cli/handlers.py - prompts for description, calls service, displays result
- [x] T013 [US1] Wire add command (menu option 1) in src/cli/menu.py to add handler

**Checkpoint**: User Story 1 complete - can add todos with validation and confirmation

---

## Phase 4: User Story 2 - View All Todo Items (Priority: P1) 🎯 MVP

**Goal**: Display all todo items with ID, description, and completion status

**Independent Test**: Add 2-3 items → Select "2. View all todos" → Confirm all items display correctly

### Implementation for User Story 2

- [x] T014 [US2] Implement repository.get_all() method in src/repository/todo_repository.py - returns list of all todos
- [x] T015 [US2] Implement TodoService.view_all() method in src/services/todo_service.py - returns repository todos
- [x] T016 [US2] Implement view handler in src/cli/handlers.py - calls service, formats and displays todos or empty message
- [x] T017 [US2] Wire view command (menu option 2) in src/cli/menu.py to view handler

**Checkpoint**: User Stories 1 AND 2 complete - can add and view todos (MVP complete)

---

## Phase 5: User Story 3 - Mark Todo Item Complete (Priority: P2)

**Goal**: Allow users to mark a todo item as complete by ID

**Independent Test**: Add item → Select "3. Mark complete" → Enter ID → View to confirm status changed to [x]

### Implementation for User Story 3

- [x] T018 [US3] Implement repository.get_by_id(id) method in src/repository/todo_repository.py - returns Todo or None
- [x] T019 [US3] Implement repository.mark_complete(id) method in src/repository/todo_repository.py - sets completed=True
- [x] T020 [US3] Implement TodoService.complete_todo(id) method in src/services/todo_service.py - validates ID, handles already-complete case
- [x] T021 [US3] Implement complete handler in src/cli/handlers.py - prompts for ID, calls service, displays result
- [x] T022 [US3] Wire complete command (menu option 3) in src/cli/menu.py to complete handler

**Checkpoint**: User Stories 1, 2, AND 3 complete - can add, view, and complete todos

---

## Phase 6: User Story 4 - Update Todo Description (Priority: P3)

**Goal**: Allow users to update the description of an existing todo

**Independent Test**: Add item → Select "4. Update todo" → Enter ID and new description → View to confirm change

### Implementation for User Story 4

- [x] T023 [US4] Implement repository.update(id, description) method in src/repository/todo_repository.py - updates description
- [x] T024 [US4] Implement TodoService.update_todo(id, description) method in src/services/todo_service.py - validates both inputs
- [x] T025 [US4] Implement update handler in src/cli/handlers.py - prompts for ID and description, calls service, displays result
- [x] T026 [US4] Wire update command (menu option 4) in src/cli/menu.py to update handler

**Checkpoint**: User Stories 1, 2, 3, AND 4 complete - can add, view, complete, and update todos

---

## Phase 7: User Story 5 - Delete Todo Item (Priority: P3)

**Goal**: Allow users to delete a todo item by ID

**Independent Test**: Add item → Select "5. Delete todo" → Enter ID → View to confirm item removed

### Implementation for User Story 5

- [x] T027 [US5] Implement repository.delete(id) method in src/repository/todo_repository.py - removes item, returns success bool
- [x] T028 [US5] Implement TodoService.delete_todo(id) method in src/services/todo_service.py - validates ID, calls repository
- [x] T029 [US5] Implement delete handler in src/cli/handlers.py - prompts for ID, calls service, displays result
- [x] T030 [US5] Wire delete command (menu option 5) in src/cli/menu.py to delete handler

**Checkpoint**: All 5 user stories complete - full CRUD + complete functionality

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Exit handling, error cases, and final integration

- [x] T031 Implement exit handler in src/cli/handlers.py - displays "Goodbye!" and returns exit signal
- [x] T032 Wire exit command (menu option 6) in src/cli/menu.py to exit handler
- [x] T033 Add KeyboardInterrupt (Ctrl+C) and EOFError handling in src/cli/menu.py - graceful exit
- [x] T034 Create main entry point in src/main.py - initializes service and starts menu loop
- [x] T035 [P] Update pyproject.toml with console script entry point (todo-app command)
- [x] T036 Validate against quickstart.md - run full example session manually

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - User stories can proceed sequentially in priority order (P1 → P2 → P3)
  - US1 and US2 are both P1 and share foundational components
- **Polish (Phase 8)**: Depends on all user stories being complete

### User Story Dependencies

| Story | Priority | Depends On | Can Start After |
|-------|----------|------------|-----------------|
| US1 - Add | P1 | Foundational | Phase 2 complete |
| US2 - View | P1 | Foundational, benefits from US1 for testing | Phase 2 complete |
| US3 - Complete | P2 | Foundational, get_by_id from US2 | Phase 4 complete |
| US4 - Update | P3 | Foundational, get_by_id from US3 | Phase 5 complete |
| US5 - Delete | P3 | Foundational, get_by_id (shared) | Phase 5 complete |

### Within Each User Story

- Repository method before service method
- Service method before CLI handler
- CLI handler before menu wiring

### Parallel Opportunities

**Phase 1 (Setup)**:
- T003 and T004 can run in parallel after T001/T002

**Phase 2 (Foundational)**:
- T007 and T008 can run in parallel after T005/T006
- T009 can start once T008 is complete

**User Story Phases**:
- Within each story, tasks are sequential (repo → service → handler → wire)
- US4 and US5 could run in parallel (both P3, same dependencies)

---

## Parallel Example: Phase 1 Setup

```bash
# Sequential first:
Task: T001 "Create project directory structure"
Task: T002 "Create pyproject.toml"

# Then parallel:
Task: T003 "Create all __init__.py files" [P]
Task: T004 "Create README.md" [P]
```

---

## Implementation Strategy

### MVP First (User Stories 1 + 2 Only)

1. Complete Phase 1: Setup (T001-T004)
2. Complete Phase 2: Foundational (T005-T009)
3. Complete Phase 3: User Story 1 - Add (T010-T013)
4. Complete Phase 4: User Story 2 - View (T014-T017)
5. **STOP and VALIDATE**: Test add + view workflow
6. You now have a working MVP!

### Incremental Delivery

1. Setup + Foundational → Foundation ready
2. Add User Story 1 (Add) → Add todos works
3. Add User Story 2 (View) → Add + View works (MVP!)
4. Add User Story 3 (Complete) → Full tracking workflow
5. Add User Stories 4-5 (Update, Delete) → Full CRUD
6. Polish → Production-ready

### Suggested Commit Points

- After T004: "chore: initialize project structure"
- After T009: "feat: add foundational components (model, repo, validators, formatters)"
- After T017: "feat: implement add and view operations (MVP)"
- After T022: "feat: implement mark complete operation"
- After T030: "feat: implement update and delete operations"
- After T036: "feat: add exit handling and entry point (Phase I complete)"

---

## Summary

| Metric | Value |
|--------|-------|
| **Total Tasks** | 36 |
| **Setup Tasks** | 4 (Phase 1) |
| **Foundational Tasks** | 5 (Phase 2) |
| **US1 Tasks** | 4 (Phase 3) |
| **US2 Tasks** | 4 (Phase 4) |
| **US3 Tasks** | 5 (Phase 5) |
| **US4 Tasks** | 4 (Phase 6) |
| **US5 Tasks** | 4 (Phase 7) |
| **Polish Tasks** | 6 (Phase 8) |
| **MVP Scope** | T001-T017 (17 tasks) |
| **Parallelizable Tasks** | 4 marked [P] |

---

## Notes

- [P] tasks = different files, no dependencies on incomplete tasks
- [Story] label maps task to specific user story for traceability
- Each user story is independently completable after foundational phase
- Commit after each phase or logical group
- Stop at any checkpoint to validate functionality
- All file paths are relative to repository root
