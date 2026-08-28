# Implementation Plan: Interactive Rock-Paper-Scissors CLI

**Branch**: `001-rps-cli` | **Date**: 2026-08-28 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/001-rps-cli/spec.md`

## Summary

A single human plays Rock-Paper-Scissors against the computer at the terminal. Each
round: the player types a move, the computer picks one at random, the app prints both
moves and the outcome, and updates a running score (player / computer / ties). After
each round the app asks to play again or quit; on quit it prints the final score.

**Technical approach**: One small Python 3 script using only the standard library
(`random` for the computer move, built-in `input`/`print` for I/O). No external
dependencies, no frameworks, no packaging. A few plain functions plus one interactive
loop — the simplest thing that runs and demos the happy path.

## Technical Context

**Language/Version**: Python 3 (any recent 3.x; assume 3.10+)

**Primary Dependencies**: None — Python standard library only (`random`)

**Storage**: N/A (score lives in memory for the session only)

**Testing**: Manual smoke test of the happy path (per Constitution Principle V). No test
framework.

**Target Platform**: Local terminal (Linux/macOS/Windows) running `python`

**Project Type**: Single-file CLI

**Performance Goals**: N/A — interactive, human-paced

**Constraints**: Must run with a stock Python 3 install; zero setup beyond `python`

**Scale/Scope**: One local player, one script, ~1 screen of code

## Constitution Check

*GATE: Must pass before Phase 0. Re-checked after design below.*

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Spec-Kit Is Mandatory | PASS | Spec exists; this is the `plan` phase in order. |
| II. Phase Gates Non-Negotiable | PASS | Spec approved before planning; no code written here. |
| III. POC Speed Over Polish | PASS | Single stdlib script; no frameworks, no abstraction. |
| IV. Happy-Path Definition of Done | PASS | Plan targets the happy path; edge cases out of scope. |
| V. Smoke-Test-Only QA | PASS | Validation is a manual smoke test (see quickstart.md). |

**Result**: PASS — no violations, Complexity Tracking not required.

## Project Structure

### Documentation (this feature)

```text
specs/001-rps-cli/
├── plan.md              # This file
├── research.md          # Phase 0 output (decisions)
├── data-model.md        # Phase 1 output (in-memory state)
├── quickstart.md        # Phase 1 output (run + smoke test)
└── tasks.md             # Phase 2 output (/speckit-tasks — NOT created here)
```

### Source Code (repository root)

```text
src/
└── rps.py               # The entire app: helpers + interactive loop; run with `python src/rps.py`
```

**Structure Decision**: One file, `src/rps.py`. A CLI this small needs no package layout,
no `models/` or `services/` split, and no test directory (QA is a manual smoke test).
`src/` is used only to keep the repo root tidy; a bare `rps.py` at root is equally
acceptable if the Implementer prefers.

## Design

### Functions (all module-level, no classes)

- `MOVES = ("rock", "paper", "scissors")` — the valid moves.
- `BEATS = {"rock": "scissors", "scissors": "paper", "paper": "rock"}` — winner → loser.
- `computer_move() -> str` — return `random.choice(MOVES)`.
- `read_move() -> str` — prompt the player, lowercase/strip the input, re-prompt until it
  is one of `MOVES`. Lenient guard only (case + whitespace); no other hardening.
- `resolve(player: str, computer: str) -> str` — return `"tie"`, `"player"`, or
  `"computer"` using `BEATS` (identical moves tie; `BEATS[player] == computer` → player
  wins; otherwise computer wins).
- `play_again() -> bool` — ask to play again; accept lenient yes/no (e.g. `y`/`yes` →
  True, `n`/`no`/`quit`/`q` → False), re-prompt on anything else.
- `main()` — the interactive loop: keep a score dict `{"player": 0, "computer": 0,
  "ties": 0}`; each round read the move, get the computer move, print both moves and the
  outcome, update and print the running score, then ask to play again; on quit print the
  final score and exit.

Guarded by `if __name__ == "__main__": main()`.

### Round flow (happy path)

1. Prompt → `read_move()` (re-prompts on invalid).
2. `computer_move()`.
3. `resolve(...)` → print "You chose X, computer chose Y — you win/lose/tie".
4. Update score dict; print running score.
5. `play_again()` → loop or print final score and stop.

## Out of Scope (mirrors spec)

Explicitly NOT doing any of the following for this POC:

- No persistence, no files, no database — score is in-memory for the session only.
- No networking, no multiplayer, no server.
- No GUI — terminal `input`/`print` only.
- No AI/strategy — computer move is uniform random.
- No exhaustive input validation — only a lenient case/whitespace guard with re-prompt.
- No test framework, no CI, no linters/type-checkers — QA is a single manual smoke test.
- No classes, config files, plugin systems, or premature abstraction.

## Post-Design Constitution Re-Check

Design is one stdlib file with a handful of pure-ish functions and one loop — still PASS
on all five principles. No new complexity introduced; Complexity Tracking not needed.

## Complexity Tracking

No violations — section intentionally empty.
