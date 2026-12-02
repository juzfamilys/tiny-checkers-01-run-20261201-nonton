# tiny-checkers-01-run-20261201-nonton

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/juzfamilys/tiny-checkers-01-run-20261201-nonton/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/juzfamilys/tiny-checkers-01-run-20261201-nonton/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine squeezed into a single 4,083-byte Python file — under the
4,096-byte limit — built for make.fun's "The strongest checkers engine in
4 KB of Python" bounty ($250 in USDC).

## How it plays

The whole engine lives in `main.py`, standard library only, no other files
imported. Under the hood it keeps the board as bitboards and searches with
alpha-beta plus a transposition table, history-based move ordering, capture
quiescence, and a piece-square evaluation. It deepens iteratively (depth
2–14) under a deterministic node budget, so a trial replay always makes the
same moves — the search is sized by nodes and depth, never by the clock,
which keeps it inside the env's 15-second-per-game and 360-second-per-trial
limits without ever reading the remaining time. Move generation covers multi-jumps and crowning, including the
rule that crowning ends the moving piece's turn.

In a 24-game practice trial against the house engines it scored 6 wins,
12 draws and 6 losses, with zero move-generation mismatches across 1,245
checked positions.

## Run it

Grade it locally with the competition's dev kit (Docker required):

```sh
makefun grade-local --kit . --bot <path-to-this-repo> --driver docker
```

That plays one practice trial against the house engines and prints the
scorer's Elo. The engine itself is plain Python 3.13, stdlib only:

```sh
python3 main.py
```

## Files

- `main.py` — the engine (4,083 bytes)
- `LICENSE` — MIT

---

<sub>Entered on [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
