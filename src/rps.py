"""Interactive Rock-Paper-Scissors CLI.

Single-file implementation. Stdlib only.
Run: python src/rps.py
"""

import random

MOVES = ("rock", "paper", "scissors")
BEATS = {"rock": "scissors", "scissors": "paper", "paper": "rock"}


def computer_move() -> str:
    return random.choice(MOVES)


def read_move() -> str:
    while True:
        raw = input("Your move (rock/paper/scissors): ")
        move = raw.strip().lower()
        if move in MOVES:
            return move
        print(f"  Invalid move '{raw}'. Please enter rock, paper, or scissors.")


def resolve(player: str, computer: str) -> str:
    if player == computer:
        return "tie"
    if BEATS[player] == computer:
        return "player"
    return "computer"


def play_again() -> bool:
    while True:
        raw = input("Play again? (y/n): ")
        answer = raw.strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no", "q", "quit"):
            return False
        print("  Please answer y or n.")


def main():
    score = {"player": 0, "computer": 0, "ties": 0}
    print("=== Rock Paper Scissors ===")
    while True:
        player = read_move()
        computer = computer_move()
        winner = resolve(player, computer)

        print(f"  You: {player}  |  Computer: {computer}")
        if winner == "tie":
            print("  It's a tie!")
            score["ties"] += 1
        elif winner == "player":
            print("  You win this round!")
            score["player"] += 1
        else:
            print("  Computer wins this round!")
            score["computer"] += 1

        print(f"  Score — You: {score['player']}  Computer: {score['computer']}  Ties: {score['ties']}")

        if not play_again():
            break

    print("\n=== Final Score ===")
    print(f"  You: {score['player']}  Computer: {score['computer']}  Ties: {score['ties']}")
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
