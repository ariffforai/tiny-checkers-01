# Tiny Checkers — a 4 KB checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ariffforai/tiny-checkers-01/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ariffforai/tiny-checkers-01/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A checkers engine in 4,072 bytes of Python for the [make.fun tiny-checkers bounty](https://make.fun/c/tiny-checkers-01-run-20261201) ([bounty page](https://make.fun/bounty/tiny-checkers-01-run-20261201)). Negamax alpha-beta with a transposition table, iterative deepening to a fixed 40,000-node budget, capture-only quiescence, PVS, late-move reductions, killer moves, futility pruning and a history heuristic, over a 32-square board with piece-square evaluation. A cumulative node-budget guard halves the per-move budget late in a trial so the 360-second think cap is never hit. Deterministic: no clock, no unseeded randomness. Standard library only.

## Design

- 32-square array board (1/-1 men, 2/-2 kings), precomputed step/jump tables.
- Compulsory capture with full multi-jump; crowning ends the move.
- Eval: man 100 / king 130, piece-square tables (men: advancement, centre, back-rank guard; kings: centralisation), tempo +4 for the side to move.
- Search: negamax alpha-beta, incremental Zobrist transposition table, iterative deepening to a fixed node budget, capture-only quiescence, PVS, late-move reductions, killer moves, futility pruning at depth 1–2, history heuristic. A cumulative node-budget guard (halve at 21M nodes, quarter at 28M) keeps the whole trial inside the 360 s think cap.

## Run

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

It plays the trial against the env and exits when the trial is over.

## v2 trials

king=130, three-trial mean Elo 991 (trial-0 1045, trial-1 906, trial-2 1022).
Think ~301s of the 360s cap, 0 illegal-move fallbacks, max single move ~3.2s.
