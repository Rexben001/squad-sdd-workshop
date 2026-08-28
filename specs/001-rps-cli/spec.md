# Feature Specification: Interactive Rock-Paper-Scissors CLI

**Feature Branch**: `001-rps-cli`

**Created**: 2026-08-28

**Status**: Draft

**Input**: User description: "Interactive Rock-Paper-Scissors CLI app in Python — the human plays against the computer at the terminal, entering rock/paper/scissors, seeing the computer's choice and the round result, with a simple play-again / quit loop and a running score."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Play against the computer until you quit (Priority: P1)

A person runs the app in their terminal and plays repeated rounds against the computer.
Each round they choose rock, paper, or scissors and immediately see the computer's move
and who won. A running score (player wins, computer wins, ties) is tracked, and after
each round they choose to play again or quit. On quitting, the final score is shown.

**Independent Test**: Run the app, play a round, play a second round, then quit, and
confirm each round shows both moves and the outcome, and the final score reflects every
round.

**Acceptance Scenarios**:

1. **Given** the app prompts for a move, **When** the player enters `rock`, **Then** the
   app shows the computer's move and states whether the player won, lost, or tied
   (rock beats scissors, scissors beats paper, paper beats rock; identical moves tie).
2. **Given** a round has finished, **When** the player chooses to play again and then
   later chooses to quit, **Then** another round starts on "play again" and the final
   running score (player wins, computer wins, ties) is shown on "quit".

> Input guard: unrecognized move or play-again responses cause a simple re-prompt; no
> further input handling.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The app MUST run a loop where, each round, it prompts the single human
  player to choose rock, paper, or scissors and the computer picks one of the three at
  random.
- **FR-002**: The app MUST show the computer's move and the round outcome (player win,
  computer win, or tie) using standard rules: rock beats scissors, scissors beats paper,
  paper beats rock; identical moves tie.
- **FR-003**: The app MUST track and display a running score of player wins, computer
  wins, and ties across the session.
- **FR-004**: After each round the app MUST ask whether to play again, starting a new
  round if the player continues and ending the session if they quit.
- **FR-005**: On quit, the app MUST display the final running score before exiting.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A player can play multiple consecutive rounds and quit at will via the
  play-again loop.
- **SC-002**: Each round shows both moves and a correct outcome under standard rules for
  every valid move.
- **SC-003**: The final score shown on quit correctly reflects every round played.

## Out of Scope

- AI opponent strategy — the computer plays purely at random.
- Persistence, networking, or multiplayer.
- Any graphical user interface — terminal only.
- Input hardening beyond a simple re-prompt on invalid entry.

## Assumptions

One human plays locally at a single terminal; entries are treated leniently for case and
whitespace; the session runs until the player quits.
