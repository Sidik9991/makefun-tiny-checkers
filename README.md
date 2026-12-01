[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Sidik9991/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Sidik9991/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Tiny Checkers — 4 KB Python engine

Entry for the make.fun bounty [The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` is the whole engine: alpha-beta search with iterative deepening to a
fixed node budget (deterministic, no clock), a transposition table, capture
quiescence (captures are forced in English draughts), MVV move ordering, and a
material + advancement/centre evaluation that knows the 40-ply no-capture draw
rule. It speaks to the trial env over `MAKEFUN_ENV_URL` and plays the house
ladder game after game.
