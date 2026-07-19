# Project Forge: Product Vision

## 1. Vision

Project Forge is an AI-powered autonomous content creation platform. Its vision is to run a YouTube channel with minimal human intervention and, over time, enable people to automate content creation across multiple platforms through a SaaS product.

## 2. Mission

Build an autonomous AI platform capable of creating, publishing, and improving YouTube content with minimal human intervention.

## 3. Problem Statement

Creating and operating a content channel requires a sequence of content decisions and production activities. Project Forge is intended to automate that lifecycle, beginning with the question:

> What YouTube video should I create today?

The specific user workflows, pain points, and success criteria beyond this documented objective are _to be defined_.

## 4. Target Users

The repository does not yet define target user personas. The stated long-term audience is people who want to automate content creation across multiple platforms.

Detailed primary users, secondary users, and user-role permissions are _to be defined_.

## 5. Primary Use Cases

The current roadmap identifies these intended content-creation use cases:

1. Discover content topics.
2. Research selected topics.
3. Generate scripts.
4. Produce media.
5. Publish content.
6. Analyze content performance.
7. Improve the system through Forge Brain.

Only topic discovery is currently implemented. The remaining use-case behavior is _to be defined_.

## 6. MVP Scope (Version 1.0)

The documented MVP foundation is the Topic Discovery Engine. It currently provides:

- A FastAPI `GET /topics/` endpoint.
- Typed topic candidates containing title, source, category, and score.
- A modular connector framework.
- Static YouTube topic candidates.
- Reddit topic discovery through unauthenticated public JSON feeds, with configurable timeout, user agent, and enabled subreddits.
- Failure-safe handling of Reddit timeouts, HTTP errors, and invalid JSON.

The definitive Version 1.0 release scope, dates, and acceptance criteria are _to be defined_.

## 7. Non-Goals for Version 1.0

Based on the currently deferred scope, Version 1.0 does not include:

- AI-based topic ranking.
- Additional external topic-source integrations beyond the current Reddit connector.
- Provider-specific ranking or source configuration.
- The roadmap’s Research, Script, Media, Publishing, Analytics, or Forge Brain engines.

Any additional non-goals are _to be defined_.

## 8. Long-Term Vision

Project Forge is intended to evolve from YouTube-focused topic discovery into a SaaS platform that automates content creation across multiple platforms. The planned architecture includes Topic Discovery, Research, Script, Media, Publishing, Analytics, and Forge Brain modules.

## 9. Product Principles

Project Forge is guided by the documented architectural and product-direction principles:

- Modular architecture
- Provider-agnostic AI
- API-first design
- Testability
- Observability
- Documentation

## 10. Success Metrics

Success metrics are not yet defined in the repository.

The following metric definitions remain _to be defined_:

- Topic-discovery usefulness and quality
- Automation level achieved for the content lifecycle
- Content publishing and improvement outcomes
- Platform adoption and user satisfaction
