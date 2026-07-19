# Project Forge: Changelog

All notable changes to Project Forge are documented here.

## Unreleased

### Added

- Sprint 1 Topic Discovery Engine MVP with modular topic providers.
- Static YouTube topic candidates and placeholder Reddit and news providers.
- Typed topic models and a `GET /topics/` response containing status, count, and topics.
- Basic unit tests for topic discovery providers and service aggregation.
- FG-003.1 API contract tests for the `GET /topics/` response.
- FG-004 reusable connector framework with `TopicConnector` and `ConnectorManager`.
- Migrated topic discovery to connectors while preserving the existing topic API contract.
- Unit tests for connector manager aggregation.
- FG-005 Reddit connector using unauthenticated public subreddit JSON feeds.
- Configurable Reddit request timeout, user agent, and enabled subreddits.
- Failure-safe Reddit handling for timeouts, HTTP errors, and invalid JSON, with mocked unit tests.
- FG-006 deterministic topic normalization and duplicate merging before API responses are returned.
- Added `NormalizedTopic` and tests for case, punctuation, whitespace, ordering, and score averaging.

## [0.1.0] — Sprint 0

### Added

- Initial project structure
- Poetry configuration
- Git repository
- Development environment
