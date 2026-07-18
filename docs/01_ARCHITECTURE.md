# Project Forge: Architecture

## Architectural Direction

Project Forge is intended to be a modular, provider-agnostic, API-first AI platform. The documented design principles are:

- Modular architecture
- Provider-agnostic AI
- API-first design
- Testability
- Observability
- Documentation

## Core Modules

The architecture document identifies these planned modules:

1. Forge Brain
2. Topic Discovery Engine
3. Research Engine
4. Script Engine
5. Media Engine
6. Publishing Engine
7. Analytics Engine

Their interfaces, responsibilities, data flow, and implementation status are _to be defined_.

## Current Implementation

The current application is a FastAPI service under `apps/api`.

| Endpoint | Purpose | Current behavior |
| --- | --- | --- |
| `GET /` | Service status | Returns project name, version, and `running` status. |
| `GET /topics/` | Topics API | Returns a static list of example topics. |

## Repository Layout

| Location | Current role |
| --- | --- |
| `apps/api/` | FastAPI application and routes. |
| `database/` | Reserved for database-related work. |
| `docker/` | Reserved for container-related work. |
| `scripts/` | Reserved for project scripts. |
| `services/` | Reserved for service-layer work. |
| `shared/` | Reserved for shared code. |
| `tests/` | Reserved for tests. |
| `docs/` | Project documentation. |

## Data and Infrastructure

PostgreSQL, Redis, ChromaDB, Docker, and Next.js are listed in the project technology stack. Their configuration and active integration status are _to be defined_.

## Architecture Placeholders

- API versioning policy: _To be defined._
- Authentication and authorization: _To be defined._
- Database schema and migrations: _To be defined._
- Background jobs and queues: _To be defined._
- AI-provider abstraction: _To be defined._
- Observability implementation: _To be defined._
- Deployment topology: _To be defined._
