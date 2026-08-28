<!--
Sync Impact Report
Version change: (template stub, unversioned) → 1.0.0
Bump rationale: Initial ratification of a concrete project constitution replacing the
  placeholder scaffold. MAJOR baseline set to 1.0.0.
Modified principles: all placeholders replaced with concrete POC-team principles
  - [PRINCIPLE_1_NAME] → I. Spec-Kit Is Mandatory
  - [PRINCIPLE_2_NAME] → II. Phase Gates Are Non-Negotiable
  - [PRINCIPLE_3_NAME] → III. POC Speed Over Polish
  - [PRINCIPLE_4_NAME] → IV. Happy-Path Definition of Done
  - [PRINCIPLE_5_NAME] → V. Smoke-Test-Only QA
Added sections: Additional Constraints; Development Workflow
Removed sections: none
Deferred TODOs: none
-->

# Squad SDD Workshop Constitution

## Core Principles

### I. Spec-Kit Is Mandatory
All work MUST flow through the spec-kit workflow in strict order:
constitution → specify → plan → tasks → implement. If it did not come through
spec-kit, it does not exist and MUST NOT be merged. The Spec-Kit Owner drives every
phase transition. Rationale: a single, shared workflow keeps a fast-moving POC team
aligned and prevents ad-hoc work from bypassing review.

### II. Phase Gates Are Non-Negotiable
No planning before a spec exists. No code before tasks exist. Each artifact is the
single source of truth for the phase that follows it, and downstream agents follow it
rather than improvising. Rationale: gating catches ambiguity early, when it is cheap,
instead of after code is written.

### III. POC Speed Over Polish
This team ships proofs of concept. Prioritize a working demo over robustness, scale, or
polish. No gold-plating: build the happy path and stop. `clarify` runs ONLY when a spec
is genuinely ambiguous, and `analyze` is skipped by default. Rationale: ceremony that
does not move the demo forward is waste.

### IV. Happy-Path Definition of Done
A feature is done when the app runs and the happy path works end-to-end. Edge cases,
exhaustive input hardening, persistence, and non-essential polish are explicitly out of
scope unless a spec names them. Rationale: a clear, modest bar lets the team declare
completion honestly and quickly.

### V. Smoke-Test-Only QA
Quality is verified with a quick smoke test of the happy path, not exhaustive suites.
Run the app, exercise the primary flow, confirm it works. Rationale: for a POC, a fast
manual confirmation gives enough confidence without slowing the demo.

## Additional Constraints

- Feature specs, plans, tasks, and constitution live under the spec-kit structure
  (`.specify/` and `specs/`); these are authoritative and MUST be kept current.
- Prefer the simplest technology that satisfies the spec. Default to the language and
  minimal dependencies the spec names; do not add frameworks the happy path does not need.
- Team decisions that affect others are recorded via the decisions inbox so the shared
  record stays accurate.

## Development Workflow

- The Spec-Kit Owner owns phase order and hard-stops any attempt to jump ahead.
- Roles hand off in sequence: Spec-Kit Owner (constitution, specify, tasks) → Planner
  (plan) → Implementer (code) → Tester (smoke test).
- `clarify` is invoked only for real, blocking ambiguity; `analyze` is skipped.
- Definition of done for the whole project: the app runs and the happy path works
  end-to-end.

## Governance

This constitution supersedes ad-hoc practices. Amendments require documenting the change,
bumping the version per semantic versioning, and stating the rationale.

- MAJOR: backward-incompatible governance or principle removals/redefinitions.
- MINOR: a new principle or section, or materially expanded guidance.
- PATCH: clarifications, wording, and non-semantic refinements.

Every phase transition MUST verify compliance with these principles. Complexity that is
not justified by the spec MUST be removed. When a rule blocks progress, raise it to the
Spec-Kit Owner rather than working around it.

**Version**: 1.0.0 | **Ratified**: 2026-08-28 | **Last Amended**: 2026-08-28
