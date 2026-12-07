[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/RizkiMulyadi18/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/RizkiMulyadi18/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Driftlight Checkers

A checkers (English draughts) engine in a single Python file of at most
4,096 bytes, written for make.fun's "strongest checkers engine in 4 KB of
Python" bounty. It plays through the make.fun env: it asks for the game in
play, answers each served position with a legal move, and exits when the
trial is done.

## How it plays

- Board: the 32 dark squares in the env's order, with step and jump
  neighbour tables built at startup. Captures come from a multi-jump
  depth-first walk (jumped pieces are removed as they are jumped; a man
  reaching the far rank is crowned and stops), and captures are compulsory,
  exactly as the env's referee rules them.
- Search: iterative-deepening negamax alpha-beta under a fixed node budget
  that grows as pieces come off (never a clock, so a replay plays the same
  moves), with a transposition table, capture-value move ordering and a
  capture-only quiescence search. A lone legal move is played at once.
- Evaluation: material (man 100, king 260) plus piece-square tables for men
  (advancement, centre, back-rank guard) and kings (centralisation), kept
  incrementally as moves are made and unmade. A material lead is magnified
  as the board empties, and the 40-ply no-capture draw counter is honoured
  inside the search.

Deterministic: no clock reads, no unseeded randomness.
