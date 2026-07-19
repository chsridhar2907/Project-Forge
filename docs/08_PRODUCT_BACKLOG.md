# Project Forge: Product Backlog

## Purpose

This backlog consolidates the repository roadmap and completed work into product-oriented items. It does not define scope beyond the existing documentation; details not yet documented remain placeholders.

## Backlog

| Epic | Feature ID | Title | Priority | Description | Dependencies | Status |
| --- | --- | --- | --- | --- | --- | --- |
| Topic Discovery Engine | FG-003 | Topic Discovery Engine MVP | High | Return topic candidates through a modular service and typed API response. | Sprint 0 foundation | Complete |
| Topic Discovery Engine | FG-003.1 | Topics API Contract Tests | High | Verify the `GET /topics/` HTTP contract and documented response schema. | FG-003 | Complete |
| Topic Discovery Engine | FG-004 | External Connector Framework | High | Provide a reusable connector abstraction and manager for topic sources. | FG-003 | Complete |
| Topic Discovery Engine | FG-005 | Reddit Connector | High | Discover and normalize topics from Reddit public JSON feeds with failure-safe handling. | FG-004 | Complete |
| Topic Discovery Engine | FG-006 | Topic Normalization & Deduplication | High | Normalize titles and merge duplicate connector results with averaged scores. | FG-004 | Complete |
| Topic Discovery Engine | TD-001 | Additional External Topic Connectors | Medium | Implement the deferred external data-source integrations supported by the connector architecture; the News connector is currently a placeholder. | FG-004 | Planned |
| Topic Discovery Engine | TD-002 | Topic Ranking | Medium | Add the deferred AI-based topic ranking capability. | FG-003, available topic sources | Planned |
| Research Engine | RE-001 | Research Engine | High | Build the roadmap’s planned Research Engine. Detailed behavior is _to be defined_. | Topic Discovery Engine | Planned |
| Script Engine | SE-001 | Script Engine | High | Build the roadmap’s planned Script Engine. Detailed behavior is _to be defined_. | Research Engine | Planned |
| Media Engine | ME-001 | Media Engine | Medium | Build the roadmap’s planned Media Engine. Detailed behavior is _to be defined_. | Script Engine | Planned |
| Publishing Engine | PE-001 | Publishing Engine | Medium | Build the roadmap’s planned Publishing Engine. Detailed behavior is _to be defined_. | Media Engine | Planned |
| Analytics Engine | AE-001 | Analytics Engine | Medium | Build the roadmap’s planned Analytics Engine. Detailed behavior is _to be defined_. | Publishing Engine | Planned |
| Forge Brain | FB-001 | Forge Brain | High | Build the roadmap’s planned Forge Brain module. Detailed behavior is _to be defined_. | Topic Discovery, Research, Script, Media, Publishing, and Analytics engines | Planned |

## Backlog Notes

- Completed items reflect the implementation and tests recorded in the current sprint and changelog.
- The priorities are planning priorities for the documented roadmap; scheduling, estimates, owners, and acceptance criteria remain _to be defined_.
- Items are ordered according to the existing sprint roadmap where a dependency is documented or implied by the module sequence.
