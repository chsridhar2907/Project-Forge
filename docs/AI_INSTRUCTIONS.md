# Project Forge: AI Instructions

## Purpose

This document provides repository-grounded instructions for AI-assisted work on Project Forge.

## Product Context

Project Forge is an AI-powered autonomous content creation platform. Its near-term focus is YouTube content creation; its longer-term direction is a SaaS platform for automating content creation across multiple platforms.

## Architectural Intent

When proposing or implementing work, respect the documented principles:

- Modular architecture
- Provider-agnostic AI
- API-first design
- Testability
- Observability
- Documentation

## Current Scope

- The current phase is Sprint 0 — Foundation.
- Sprint 1 is planned around the Topic Discovery Engine.
- The current FastAPI application exposes root status and placeholder topic routes.

## Working Rules

- Base changes on repository evidence and explicit user direction.
- Do not present placeholders or static example data as implemented product capability.
- Keep documentation in sync with durable project decisions and roadmap changes.
- Identify missing requirements as _to be defined_ rather than assuming them.

## Unknowns to Preserve

The repository does not yet define detailed requirements for authentication, database schema, deployment, AI providers, background processing, user roles, or success metrics. Treat these as open design areas until they are specified.
