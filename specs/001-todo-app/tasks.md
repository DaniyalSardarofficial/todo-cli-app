---

description: "Task list for Todo In-Memory Console Application"
---

# Tasks: Todo In-Memory Console Application

**Input**: Design documents from `/specs/001-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The feature specification explicitly requires validation against acceptance criteria, so tests will be included.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan with src/, tests/ directories
- [X] T002 [P] Initialize Python 3.13+ project with requirements.txt/pyproject.toml and UV configuration
- [X] T003 [P] Create required folders: specs-history/, and root files README.md

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create Task data model in src/models/task.py following data-model.md specifications
- [X] T005 [P] Create TaskManager service in src/services/task_manager.py with in-memory storage structure
- [X] T006 Create basic CLI structure in src/cli/main.py
- [X] T007 Setup error handling and validation infrastructure

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their todo list with title and description

**Independent Test**: Can be fully tested by adding a new task with a title and description and verifying it appears in the task list with a unique ID.

### Tests for User Story 1 (required for acceptance criteria) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T008 [P] [US1] Unit test for Task model validation in tests/unit/test_task.py
- [X] T009 [P] [US1] Contract test for add command in tests/contract/test_cli_contract.py
- [X] T010 [P] [US1] Integration test for add task functionality in tests/integration/test_add_task.py

### Implementation for User Story 1

- [X] T011 [P] [US1] Implement add_task method in src/services/task_manager.py
- [X] T012 [US1] Implement add task command in src/cli/main.py
- [X] T013 [US1] Add validation for title and description length in src/services/task_manager.py
- [X] T014 [US1] Add error handling for empty titles in src/services/task_manager.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Enable users to view all their tasks with ID, Title, Description, and Status

**Independent Test**: Can be fully tested by adding several tasks and then viewing them all to verify they display correctly with all required information.

### Tests for User Story 2 (required for acceptance criteria) ⚠️

- [X] T015 [P] [US2] Contract test for view command in tests/contract/test_cli_contract.py
- [X] T016 [P] [US2] Integration test for view all tasks functionality in tests/integration/test_view_tasks.py

### Implementation for User Story 2

- [X] T017 [P] [US2] Implement get_all_tasks method in src/services/task_manager.py
- [X] T018 [US2] Implement view task command in src/cli/main.py with table formatting
- [X] T019 [US2] Add formatting for task display with ID, Title, Description, Status

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task (Priority: P2)

**Goal**: Enable users to update existing tasks with new title and/or description

**Independent Test**: Can be fully tested by updating an existing task's title or description and verifying the changes persist in the task list.

### Tests for User Story 3 (required for acceptance criteria) ⚠️

- [X] T020 [P] [US3] Contract test for update command in tests/contract/test_cli_contract.py
- [X] T021 [P] [US3] Integration test for update task functionality in tests/integration/test_update_task.py

### Implementation for User Story 3

- [X] T022 [P] [US3] Implement update_task method in src/services/task_manager.py
- [X] T023 [US3] Implement update task command in src/cli/main.py
- [X] T024 [US3] Add validation for task existence before update in src/services/task_manager.py
- [X] T025 [US3] Add validation for updated title and description length in src/services/task_manager.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Mark Task Complete/Incomplete (Priority: P2)

**Goal**: Enable users to mark tasks as complete or incomplete to track progress

**Independent Test**: Can be fully tested by marking a task as complete, then viewing the task list to verify the status has changed.

### Tests for User Story 4 (required for acceptance criteria) ⚠️

- [X] T026 [P] [US4] Contract test for toggle command in tests/contract/test_cli_contract.py
- [X] T027 [P] [US4] Integration test for toggle task status functionality in tests/integration/test_toggle_task.py

### Implementation for User Story 4

- [X] T028 [P] [US4] Implement toggle_task_status method in src/services/task_manager.py
- [X] T029 [US4] Implement toggle task command in src/cli/main.py
- [X] T030 [US4] Add validation for task existence before toggle in src/services/task_manager.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Delete Task (Priority: P3)

**Goal**: Enable users to delete tasks that are no longer needed

**Independent Test**: Can be fully tested by deleting a task and then viewing the task list to verify the task is no longer present.

### Tests for User Story 5 (required for acceptance criteria) ⚠️

- [X] T031 [P] [US5] Contract test for delete command in tests/contract/test_cli_contract.py
- [X] T032 [P] [US5] Integration test for delete task functionality in tests/integration/test_delete_task.py

### Implementation for User Story 5

- [X] T033 [P] [US5] Implement delete_task method in src/services/task_manager.py
- [X] T034 [US5] Implement delete task command in src/cli/main.py
- [X] T035 [US5] Add validation for task existence before deletion in src/services/task_manager.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T036 [P] Update README.md with setup and usage instructions from quickstart.md
- [X] T037 [P] Add documentation headers to all source files
- [X] T038 [P] Add input validation for command arguments in CLI
- [X] T039 [P] Add error handling for invalid IDs in all relevant commands
- [X] T040 [P] Add validation for edge cases (whitespace-only titles, etc.) in src/services/task_manager.py
- [X] T041 [P] Run quickstart validation to ensure all commands work as expected
- [X] T042 [P] Add performance validation to ensure <1 second response time (NFR-002)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - Depends on Task model from US1
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - Depends on Task model from US1
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - Depends on Task model from US1

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services (where applicable)
- Services before endpoints/CLI commands
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
T008 [P] [US1] Unit test for Task model validation in tests/unit/test_task.py
T009 [P] [US1] Contract test for add command in tests/contract/test_cli_contract.py
T010 [P] [US1] Integration test for add task functionality in tests/integration/test_add_task.py

# Launch all implementation tasks for User Story 1 together:
T011 [P] [US1] Implement add_task method in src/services/task_manager.py
T012 [US1] Implement add task command in src/cli/main.py
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence