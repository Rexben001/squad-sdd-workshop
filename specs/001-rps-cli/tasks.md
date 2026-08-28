---

description: "Task list for Interactive Rock-Paper-Scissors CLI"
---

# Tasks: Interactive Rock-Paper-Scissors CLI

**Input**: Design documents from `/specs/001-rps-cli/`

**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, quickstart.md

**Tests**: None. Per the Constitution (Principle V) and plan.md, QA is a single manual
smoke test — no test framework, no test tasks.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files / no dependency on incomplete work)
- **[Story]**: User story the task serves (US1)
- Exact file paths are included in each description

## Path Conventions

Single-file CLI at `src/rps.py` (repository root `src/`), run with `python src/rps.py`.

---

## Phase 1: Setup

- [x] T001 Create `src/rps.py` with a module docstring, `import random`, the constants
  `MOVES = ("rock", "paper", "scissors")` and `BEATS = {"rock": "scissors", "scissors":
  "paper", "paper": "rock"}`, and an `if __name__ == "__main__": main()` guard (a `main`
  stub is fine for now).

## Phase 2: User Story 1 — Play against the computer until you quit (P1)

**Goal**: A player runs the app, plays repeated rounds vs the computer (seeing both moves
and the outcome), tracks a running score, and quits when done — seeing the final score.

**Independent Test**: Run `python src/rps.py`, play a round, play a second round, then
quit; confirm each round shows both moves + outcome and the final score reflects every
round.

- [x] T002 [US1] In `src/rps.py`, implement `computer_move() -> str` returning
  `random.choice(MOVES)`.
- [x] T003 [US1] In `src/rps.py`, implement `read_move() -> str` that prompts the player,
  lowercases/strips the input, and re-prompts until it is one of `MOVES` (lenient
  case/whitespace guard only — no other hardening).
- [x] T004 [US1] In `src/rps.py`, implement `resolve(player: str, computer: str) -> str`
  returning `"tie"` for identical moves, `"player"` when `BEATS[player] == computer`, else
  `"computer"`.
- [x] T005 [US1] In `src/rps.py`, implement `play_again() -> bool` that asks to play
  again, accepting lenient yes (`y`/`yes`) → `True` and no (`n`/`no`/`q`/`quit`) →
  `False`, re-prompting on anything else.
- [x] T006 [US1] In `src/rps.py`, implement `main()`: keep a score dict `{"player": 0,
  "computer": 0, "ties": 0}`; loop each round — call `read_move()` and `computer_move()`,
  print both moves and the `resolve(...)` outcome, update and print the running score,
  then call `play_again()`; on quit print the final score and return.

## Phase 3: Smoke Test

- [x] T007 Run `python src/rps.py` once and play the happy path per
  `specs/001-rps-cli/quickstart.md` (play at least two rounds, then quit) to confirm the
  demo works end-to-end.

---

## Dependencies

- T001 (setup: file, constants, guard) blocks everything.
- T002–T005 depend only on T001 and are independent of each other → can be done in
  parallel.
- T006 (`main` loop) depends on T002–T005 (it calls all of them).
- T007 (smoke test) depends on T006.

## Parallel Execution Example

After T001, T002–T005 touch separate functions in the same file and have no ordering
dependency, so they may be implemented together:

```text
T002 computer_move()  |  T003 read_move()  |  T004 resolve()  |  T005 play_again()
```

## Implementation Strategy

MVP is the whole of User Story 1 (T001–T006); it is the only story. Build T001, then the
four helpers, then wire them in `main()` (T006), then smoke-test (T007). Done when the app
runs and the happy path works end-to-end.
