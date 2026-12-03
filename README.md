# Tiny Checkers

A checkers engine in at most 4 KB of Python, entered in the make.fun bounty "The strongest checkers engine in 4 KB of Python, 1 December 2026".

## Badges

[![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/argg1059/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/argg1059/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

## Engine

`main.py` is a complete checkers engine (8x8 English draughts) using alpha-beta search with iterative deepening, written in standard-library Python 3.13. It plays through the make.fun env at `MAKEFUN_ENV_URL` via `POST /game`, `POST /move`, and `POST /resign`.

## License

MIT
