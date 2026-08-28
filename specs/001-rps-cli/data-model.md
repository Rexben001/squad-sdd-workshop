# Phase 1 Data Model: Rock-Paper-Scissors CLI

**Date**: 2026-08-28 | **Feature**: `001-rps-cli`

All state is in-memory and session-scoped. No persistence, no schema, no database.

## Entities

### Move (value)
- One of the string literals: `"rock"`, `"paper"`, `"scissors"`.
- Represented as `MOVES = ("rock", "paper", "scissors")`.
- Win rules encoded as `BEATS = {"rock": "scissors", "scissors": "paper", "paper": "rock"}`
  (key beats value). Identical moves tie.

### Outcome (value)
- One of: `"tie"`, `"player"`, `"computer"` — produced by `resolve(player, computer)`.

### Score (session state)
- A dict held in `main()`: `{"player": int, "computer": int, "ties": int}`, all starting
  at `0`.
- Incremented once per round based on the round Outcome.
- Printed as the running score after each round and as the final score on quit.
- Discarded when the process exits (no persistence — see spec Out of Scope).

## State transitions

```
start → score = {player:0, computer:0, ties:0}
round:
  read player Move → pick computer Move → resolve → Outcome
  Outcome == "player"   → score.player   += 1
  Outcome == "computer" → score.computer += 1
  Outcome == "tie"      → score.ties     += 1
  play_again? yes → next round | no → print final score → end
```

No other entities. No relationships beyond the score counters aggregating round outcomes.
