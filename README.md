# tiny-checkers-01-run-20261201-nonton

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/juzfamilys/tiny-checkers-01-run-20261201-nonton/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/juzfamilys/tiny-checkers-01-run-20261201-nonton/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in one file of pure Python standard library, 4,032 bytes, built for make.fun's "The strongest checkers engine in 4 KB of Python, 1 December 2026" bounty ($250 in USDC).

## How it plays

The board is the 32 dark squares, stored as a flat list with precomputed step and jump neighbours. Move generation follows English draughts as the env plays it: captures are compulsory, a jump must continue with the same piece until it cannot, a man reaching the far rank is crowned and the move ends there, and a side with no legal move loses.

On top of that sits a negamax alpha-beta search: a transposition table, killer and history move ordering, captures ordered by the value of the piece taken, and a capture quiescence search so no leaf is left with a forced capture hanging. The evaluation counts a man as 100 and a king as 300, with bonuses for advancing men, holding the centre, and keeping the back rank. The search deepens one ply at a time under a fixed budget of 15,000 nodes per move — no clock is ever read, so a replay makes exactly the same moves.

The driver loop talks to the env alone: it reads `MAKEFUN_ENV_URL`, asks for each game with `POST /game`, and answers every position with `POST /move` until the trial reports done.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:18080 python3 main.py
```

## Local trial

Played against the kit's practice env (trial-0) — numbers below come from that run.

- Games: 24 (cap reached)
- Wins / draws / losses: 4 / 14 / 6
- Positions answered: 1,222
- Move-generation mismatches against the env's legal moves: 0
- Crashes or games lost on time: none

---

<sub>Entered on [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
