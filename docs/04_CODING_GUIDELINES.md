# Project Forge: Coding Guidelines

## Guiding Principles

Code should support the documented Project Forge principles:

- Keep the system modular.
- Preserve provider-agnostic AI boundaries where applicable.
- Design interfaces with an API-first mindset.
- Keep code testable, observable, and documented.

## Current Tooling

The development dependency set includes:

- `pytest` for testing
- `ruff` for linting
- `black` for formatting
- `mypy` for static type checking

## Python Guidelines

- Target the Python version range declared in `pyproject.toml`.
- Add type annotations where they improve clarity and static checking.
- Keep API routes focused on HTTP concerns; place reusable logic in appropriate modules as the project structure evolves.
- Add or update tests alongside behavior changes when the testing approach is established.

## Formatting and Quality

Use the repository-configured tools and settings. Specific command conventions, CI checks, coverage requirements, naming rules, and import ordering are _to be defined_.

## Documentation

- Document externally visible API behavior.
- Record durable technical decisions in `03_DECISIONS.md`.
- Update sprint and backlog documentation when work is planned or completed.
