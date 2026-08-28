# Squad Decisions

## Active Decisions

### 2026-08-28T07-48-13Z: RPS CLI — constitution ratified, spec written, clarify skipped

**Author:** Spec-Kit Expert (Spec-Kit Owner)

#### What was decided

1. **Constitution ratified at v1.0.0** (`.specify/memory/constitution.md`). Key
   principles: spec-kit mandatory, phase gates non-negotiable (no plan before spec, no
   code before tasks), POC speed over polish, happy-path definition of done,
   smoke-test-only QA.

2. **Spec written** for the interactive Rock-Paper-Scissors CLI at
   `specs/001-rps-cli/spec.md` on branch/dir `001-rps-cli`. Scope is minimal, happy-path
   only. Explicitly OUT of scope: AI opponent strategy, persistence, networking, GUI,
   exhaustive input hardening.

3. **`clarify` SKIPPED.** The spec contains zero [NEEDS CLARIFICATION] markers and no
   blocking ambiguity for a POC RPS CLI. Per the constitution, `clarify` runs only for
   genuine ambiguity, so it was not run. `analyze` is skipped by default.

#### Downstream gates (enforced)

- **Planner** may now run `plan` — a spec exists.
- **No code** may be written until `tasks` exists. The Implementer must wait for the
  Spec-Kit Owner to run `tasks` after planning.

#### Handoff

Next phase: **Planner** runs `speckit-plan`, then returns to the Spec-Kit Owner for
`tasks`, then the Implementer builds.

### 2026-08-28T07-48-13Z: RPS CLI — single stdlib-only Python file

**Author:** Planner

#### Decision

Build the Rock-Paper-Scissors CLI as a single Python 3 file, `src/rps.py`, using only the
standard library (`random`, built-in `input`/`print`). Module-level functions
(`computer_move`, `read_move`, `resolve`, `play_again`, `main`) — no classes, no packaging,
no external dependencies, no test framework.

#### Why

- POC-speed / no gold-plating (Constitution III & IV): the happy path needs only
  randomness and console I/O, both built in.
- Keeps the Implementer's path unambiguous and the demo trivial to run: `python src/rps.py`.

#### Impact on others

- **Implementer**: build straight from `plan.md` §Design — one file, the listed functions.
- **Tester**: QA is the manual smoke test in `quickstart.md` (Constitution V); no test
  framework expected.
- **Spec-Kit Expert**: `tasks.md` should decompose against this single-file design.

#### Explicitly excluded

Persistence, networking, GUI, AI strategy, exhaustive input validation, CLI frameworks,
packaging, linters/type-checkers, and any test framework.

## Governance

- All meaningful changes require team consensus
- Document architectural decisions here
- Keep history focused on work, decisions focused on direction
