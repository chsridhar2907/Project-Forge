# Project Forge: Current Sprint

## Sprint

Sprint 1 — FG-003: Topic Discovery Engine (MVP).

## Goal

Return useful YouTube content ideas using free data sources. The Sprint 1 MVP currently uses static provider data only; it does not call external APIs or LLMs.

## Delivered Scope

- A modular `TopicService` aggregates topics from configured providers.
- `YouTubeProvider` supplies static topic candidates.
- `RedditProvider` and `NewsProvider` are provider placeholders that currently return no data.
- Topic candidates include title, source, category, and score.
- `GET /topics/` returns a success status, topic count, and typed topic objects.
- Basic unit tests cover the providers and service aggregation.
- FG-003.1 API contract tests verify the `GET /topics/` HTTP status and response schema.

## Deferred Scope

- External data-source integrations
- AI-based topic ranking
- Provider-specific ranking or source configuration

## Sprint Placeholders

- Sprint owner: _To be defined._
- Start and end dates: _To be defined._
- Acceptance criteria beyond the delivered MVP scope: _To be defined._
- Risks and blockers: _To be defined._
