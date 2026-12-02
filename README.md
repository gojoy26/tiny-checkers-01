# Tiny Checkers Engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/gojoy26/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/gojoy26/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in under 4,096 bytes of Python,
written for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201)
"The strongest checkers engine in 4 KB of Python".

`main.py` is the whole engine: it talks to the trial env over HTTP and
plays up to 24 games against the house ladder.

## Engine

- 32-square board, compulsory captures with multi-jumps, crowning ends a move.
- Negamax alpha-beta with iterative deepening to a fixed node budget
  (12,000 nodes per move), transposition table, killer moves and a
  history heuristic.
- Quiescence search over captures, with a mobility term on quiet leaves.
- Evaluation: material (man 100, king 300), piece-square terms for men
  and kings (advancement, centre, back-rank guard), and an endgame term
  that grows a material lead as pieces come off.
- Draw-aware: the search knows the 40-ply no-capture rule and treats
  a position 40 plies from the last capture as a draw.
- Fully deterministic: fixed node budgets, no clock, no unseeded
  randomness, so a replay plays the same moves.

## Size

- `main.py`: under 4,096 bytes as committed (Python 3.13, stdlib only).
- Whole repository: under 8,192 bytes. License: MIT.
