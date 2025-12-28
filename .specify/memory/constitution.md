<!--
SYNC IMPACT REPORT
Version change: N/A (initial creation) → 1.0.0
List of modified principles: N/A (initial creation)
Added sections: All sections are newly created based on the Todo In-Memory Python Console App requirements
Removed sections: N/A
Templates requiring updates:
- ✅ plan-template.md - No specific updates needed; general template already references constitution
- ✅ spec-template.md - No specific updates needed; general template already references constitution
- ✅ tasks-template.md - No specific updates needed; general template already references constitution
- ✅ adr-template.md - No specific updates needed; general template already references constitution
- ✅ No command templates found in .specify/commands/
- ✅ No runtime guidance docs found that reference constitution
Follow-up TODOs:
- TODO(RATIFICATION_DATE): Date set to 2025-01-01 as placeholder and should be updated to actual ratification date
-->
# Todo In-Memory Python Console App (Phase I) Constitution

## Core Principles

### Spec-Driven Workflow (Mandatory)
All development must follow the Agentic Dev Stack pipeline: Write a specification using Spec-Kit Plus, Generate a development plan, Break the plan into tasks, Implement each task using Qwen or Claude Code, No manual coding is allowed. Every iteration must be documented in the specs-history folder.

### Technology Constraints
The following technologies must be used: Python 3.13+, UV for environment and dependency management, Qwen for code generation, Spec-Kit Plus for specification authoring, Agentic Dev Stack workflow. No additional frameworks or libraries may be introduced unless explicitly justified in a spec.

### Test-First (Mandatory)
All functionality must have associated tests before implementation, following TDD principles where tests are written first, then code is implemented to pass those tests.

### Memory-Only Persistence
All data must exist only in memory with no file I/O, database, or external persistence allowed. IDs must be auto-incrementing integers starting from 1.

### Clean Code and Readability
Follow Pythonic naming conventions, Use modular functions, Avoid duplication, Ensure readability for judges and LLMs.

### Console UX Requirements
Commands must be simple and predictable, Error messages must be explicit and unambiguous, No hidden features or undocumented behavior.

## Functional Requirements

The application must support: Add Task (with title and description), Delete Task (by ID with error handling), Update Task (by ID with selective field updates), View All Tasks (displaying ID, Title, Description, and Status), Mark Task Complete/Incomplete (by ID with error handling).

## Development Workflow

All development must follow Spec-Kit Plus workflow, Code must be generated using Qwen, No manual coding is allowed, All changes must be documented in specs-history folder.

## Governance

This constitution defines the rules, constraints, and development workflow for building the Phase I Todo Application using Spec-Kit Plus, Qwen, and the Agentic Dev Stack. Its purpose is to ensure clarity, reproducibility, and strict adherence to spec-driven development with zero manual coding. All PRs/reviews must verify compliance with these principles. The project is complete when all five core features work correctly and the console app runs without errors.

**Version**: 1.0.0 | **Ratified**: 2025-01-01 | **Last Amended**: 2025-12-28
