[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Sidik9991/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Sidik9991/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Tiny Checkers — 2,675-byte Python engine (PVS + LMR, Elo 1054 local)

Entry for the make.fun bounty [The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` is the whole engine: an LZMA-packed source (packed form 2,675 bytes,
cap 4,096) holding a bitboard negamax with PVS, late-move reductions, a
transposition table, killer + history move ordering and capture quiescence
(captures are forced in English draughts). The evaluation adds mobility,
runaway-checker bonuses and exact king-endgame scoring to material +
advancement/centre tables, and the search knows the 40-ply no-capture draw
rule. A piece-shaped node budget with a total-node governor keeps the engine
deterministic (no clock) inside the trial clock: grade-local Elo 1054
(4W/17D/3L, 0 time losses; a looser-clock variant graded 1119), and 19W/24D/5L in 48 self-play games against the
previous 4,079-byte version. It speaks to the trial env over
`MAKEFUN_ENV_URL` and plays the house ladder game after game.
