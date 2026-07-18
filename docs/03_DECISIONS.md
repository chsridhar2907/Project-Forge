# Project Forge: Architecture and Engineering Decisions

## Recorded Decisions

| Decision | Evidence in Repository | Status |
| --- | --- | --- |
| Use Python | `pyproject.toml` defines a Python project. | Adopted |
| Use Poetry for dependency management | Poetry configuration and lockfile are present. | Adopted |
| Use FastAPI for the API | The application is implemented with FastAPI. | Adopted |
| Use a modular architecture | Listed as an architecture design principle. | Intended |
| Keep AI providers interchangeable | Provider-agnostic AI is listed as a design principle. | Intended |
| Design API-first | API-first design is listed as a design principle. | Intended |

## Technology Decisions Listed but Not Yet Detailed

The README lists PostgreSQL, Docker, Redis, ChromaDB, and Next.js. Their rationale, version constraints, and implementation decisions are _to be defined_.

## Decision Record Template

Use this format for future decisions:

```markdown
## [Decision title]

- Date: YYYY-MM-DD
- Status: Proposed | Adopted | Superseded
- Context: Why is a decision needed?
- Decision: What was decided?
- Consequences: What does this enable or constrain?
```
