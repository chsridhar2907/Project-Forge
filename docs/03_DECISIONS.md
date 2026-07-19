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
| Use a connector abstraction for topic sources | FG-004 introduces `TopicConnector` and `ConnectorManager`; all connectors return `Topic` objects. | Adopted |
| Use Reddit public JSON feeds for initial external discovery | FG-005 uses unauthenticated subreddit `hot.json` endpoints with configurable timeout, user agent, and enabled subreddits. | Adopted |
| Normalize topics before returning them | FG-006 introduces deterministic title normalization and duplicate merging with averaged scores. | Adopted |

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
