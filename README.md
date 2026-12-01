# Tiny Checkers — a 4 KB checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ariffforai/tiny-checkers-01/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ariffforai/tiny-checkers-01/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A checkers engine in 4,046 bytes of Python for the [make.fun tiny-checkers bounty](https://make.fun/c/tiny-checkers-01-run-20261201). Negamax alpha-beta with a transposition table, iterative deepening to a fixed 40,000-node budget, capture-only quiescence, PVS, late-move reductions and a history heuristic, over a 32-square board with piece-square evaluation. Deterministic: no clock, no unseeded randomness. Standard library only.

## Run

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

It plays the trial against the env and exits when the trial is over.
