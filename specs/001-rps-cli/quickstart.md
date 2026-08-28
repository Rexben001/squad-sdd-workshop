# Quickstart & Smoke Test: Rock-Paper-Scissors CLI

**Date**: 2026-08-28 | **Feature**: `001-rps-cli`

This is the validation/run guide. No implementation code here — that lands in `src/rps.py`
during the `implement` phase.

## Prerequisites

- Python 3 installed (`python --version` shows 3.x). No packages to install.

## Run

```bash
python src/rps.py
```

## CLI interaction contract

- **Move prompt**: accepts `rock` / `paper` / `scissors` (case-insensitive, surrounding
  whitespace ignored). Unrecognized input → re-prompt.
- **Round output**: shows the player's move, the computer's move, and the outcome
  (you win / you lose / tie), then the running score (player / computer / ties).
- **Play-again prompt**: `y`/`yes` continues, `n`/`no`/`q`/`quit` ends (case-insensitive).
  Unrecognized input → re-prompt.
- **On quit**: prints the final score and exits.

## Happy-path smoke test (manual — per Constitution Principle V)

1. Run `python src/rps.py`.
2. At the move prompt, type `rock`. → Expect: computer's move shown and a correct outcome
   (rock beats scissors, loses to paper, ties rock). Running score updates accordingly.
3. Choose play again (`y`). → Expect: a new round starts.
4. Play a second round with any valid move. → Expect: correct outcome and the running
   score reflects both rounds.
5. (Optional) type `ROCK ` with different case/spaces. → Expect: accepted as `rock`.
6. (Optional) type garbage (e.g. `banana`). → Expect: a simple re-prompt, no crash.
7. At the play-again prompt, quit (`n`/`quit`). → Expect: final score printed and the app
   exits cleanly.

**Pass criteria** (maps to spec success criteria):
- SC-001: multiple consecutive rounds playable, quit at will. ✅ steps 2–4, 7
- SC-002: each round shows both moves and a correct outcome. ✅ steps 2, 4
- SC-003: final score reflects every round played. ✅ steps 4, 7
