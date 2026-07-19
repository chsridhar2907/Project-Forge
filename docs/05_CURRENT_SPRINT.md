# Project Forge: Current Sprint

## Sprint

Sprint 1 — Topic Discovery Engine (FG-003 through FG-006).

## Goal

Return useful content ideas using free data sources. The Sprint 1 MVP uses static YouTube topics and Reddit's unauthenticated public JSON feeds; it does not use LLMs.

## Delivered Scope

- FG-004 introduces a reusable `TopicConnector` abstraction and `ConnectorManager`.
- `TopicService` discovers topics through `ConnectorManager` rather than providers directly.
- `YouTubeStaticConnector` supplies static topic candidates.
- FG-005 adds `RedditConnector`, which reads configured subreddit `hot.json` feeds and returns normalized topics.
- Reddit connector configuration includes request timeout, user agent, and enabled subreddits; defaults are technology, artificial, programming, and entrepreneur.
- Reddit timeouts, HTTP errors, and invalid JSON return no topics for the failed request.
- `NewsConnector` remains a placeholder that currently returns no data.
- Topic candidates include title, source, category, and score.
- FG-006 normalizes titles deterministically and merges duplicate topics before they are returned.
- Duplicate scores are averaged; first-seen title, source, and category are retained to preserve the existing API schema.
- `GET /topics/` returns a success status, topic count, and typed topic objects.
- Basic unit tests cover connectors, connector management, and service delegation.
- FG-003.1 API contract tests verify the `GET /topics/` HTTP status and response schema.

## Deferred Scope

- Additional external data-source integrations
- AI-based topic ranking
- Provider-specific ranking or source configuration

## Sprint Placeholders

- Sprint owner: _To be defined._
- Start and end dates: _To be defined._
- Acceptance criteria beyond the delivered MVP scope: _To be defined._
- Risks and blockers: _To be defined._
