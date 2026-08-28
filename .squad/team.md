# Squad Team

> squad-sdd-workshop

## Coordinator

| Name | Role | Notes |
|------|------|-------|
| Squad | Coordinator | Routes work, enforces handoffs and reviewer gates. |

## Members

| Name | Role | Charter | Status |
|------|------|---------|--------|
| Spec-Kit Expert | Spec-Kit Owner | .squad/agents/spec-kit-expert/charter.md | 🧭 Workflow Owner |
| Planner | Planner / Architect | .squad/agents/planner/charter.md | 🏗️ Active |
| Implementer | Implementer | .squad/agents/implementer/charter.md | 🔧 Active |
| Tester | Tester | .squad/agents/tester/charter.md | 🧪 Active |
| Admin | Admin | .squad/agents/admin/charter.md | 🗂️ Active |
| Scribe | Session Logger | .squad/agents/scribe/charter.md | 📋 Built-in |
| Ralph | Work Monitor | .squad/agents/ralph/charter.md | 🔄 Built-in |
| Rai | RAI Reviewer | .squad/agents/Rai/charter.md | 🛡️ Built-in |
| Fact Checker | Fact Checker | .squad/agents/fact-checker/charter.md | 🔍 Built-in |

### Model Assignments

| Agent | Model | Rationale |
|-------|-------|-----------|
| Spec-Kit Expert | claude-opus-4.8 | Deep reasoning; workflow mistakes cost the most |
| Planner | claude-opus-4.8 | Architecture/planning where mistakes cost the most |
| Implementer | claude-sonnet-4.6 | Strong coding balanced with speed/cost for high-volume work |
| Tester | claude-haiku-4.5 | Fast, cheap — quick smoke tests are lightweight |
| Admin | claude-haiku-4.5 | Fast, cheap for lightweight routine tasks |
| Squad (Coordinator) | claude-haiku-4.5 | Fast, cheap for lightweight routing |

### Team Charter — POC Speed + Spec-Kit Gated

- **Mission:** Ship proof-of-concept apps fast. This team does not build for production — prioritize speed and a working demo over robustness, scale, or polish.
- **First objective:** Interactive Rock-Paper-Scissors CLI app in Python.
- **Spec-kit is mandatory.** No work happens outside spec-kit. The Spec-Kit Expert owns and drives the workflow: `constitution → specify → plan → tasks → implement`. Use `clarify` only when a spec is genuinely ambiguous; skip `analyze`.
- **No skipping ahead:** No planning before specs exist. No code before tasks exist. The rest of the team follows the artifacts the Spec-Kit Expert produces.
- **Definition of done:** The app runs and the happy path works end-to-end. No gold-plating.
- **Testing:** Tester runs only a quick happy-path smoke test — no edge cases, no coverage chasing. Verify it works, then move to the next build.

## Coding Agent

<!-- copilot-auto-assign: false -->

| Name | Role | Charter | Status |
|------|------|---------|--------|
| @copilot | Coding Agent | — | 🤖 Coding Agent |

### Capabilities

**🟢 Good fit — auto-route when enabled:**
- Bug fixes with clear reproduction steps
- Test coverage (adding missing tests, fixing flaky tests)
- Lint/format fixes and code style cleanup
- Dependency updates and version bumps
- Small isolated features with clear specs
- Boilerplate/scaffolding generation
- Documentation fixes and README updates

**🟡 Needs review — route to @copilot but flag for squad member PR review:**
- Medium features with clear specs and acceptance criteria
- Refactoring with existing test coverage
- API endpoint additions following established patterns
- Migration scripts with well-defined schemas

**🔴 Not suitable — route to squad member instead:**
- Architecture decisions and system design
- Multi-system integration requiring coordination
- Ambiguous requirements needing clarification
- Security-critical changes (auth, encryption, access control)
- Performance-critical paths requiring benchmarking
- Changes requiring cross-team discussion

## Project Context

- **Owner:** Benjamin (Rexben) Ajewole
- **Project:** squad-sdd-workshop — POC-speed squad shipping proof-of-concept apps fast.
- **First objective:** Interactive Rock-Paper-Scissors CLI app in Python.
- **Workflow:** Spec-kit mandatory (constitution → specify → plan → tasks → implement; clarify only when ambiguous, skip analyze).
- **Created:** 2026-08-28
