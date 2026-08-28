# Phase 0 Research: Rock-Paper-Scissors CLI

**Date**: 2026-08-28 | **Feature**: `001-rps-cli`

No open `NEEDS CLARIFICATION` items — the spec is a happy-path-only POC and fully
determines the approach. Decisions below are recorded for the record.

## Decisions

### D1 — Language & runtime
- **Decision**: Python 3 (assume 3.10+), run directly with `python src/rps.py`.
- **Rationale**: Spec names Python; interactive terminal I/O is trivial with
  `input`/`print`; ubiquitous, zero install.
- **Alternatives rejected**: Other languages (not what the spec asked for); older
  Python 2 (EOL).

### D2 — Dependencies
- **Decision**: Standard library only (`random`).
- **Rationale**: The happy path needs randomness and console I/O — both built in.
  Constitution III/IV forbid frameworks the demo doesn't need.
- **Alternatives rejected**: CLI frameworks (click/typer), packaging, virtualenv — pure
  ceremony for a one-screen script.

### D3 — Structure
- **Decision**: Single file `src/rps.py`; module-level functions + one `main()` loop; no
  classes.
- **Rationale**: Smallest thing that runs and demos. No state beyond a session-scoped
  score dict.
- **Alternatives rejected**: models/services split, OOP `Game` class, config files —
  premature abstraction for a POC.

### D4 — Input handling
- **Decision**: Lenient guard only — lowercase + strip, re-prompt on unrecognized move
  or play-again answer.
- **Rationale**: Spec's Out of Scope excludes input hardening beyond a simple re-prompt.
- **Alternatives rejected**: Exhaustive validation, argument parsing, non-interactive
  modes.

### D5 — QA
- **Decision**: Manual smoke test of the happy path (see quickstart.md); no test
  framework.
- **Rationale**: Constitution V — smoke-test-only QA for POCs.
- **Alternatives rejected**: pytest/unittest suites — out of scope for the demo bar.
