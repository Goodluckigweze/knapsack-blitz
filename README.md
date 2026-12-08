# 0/1 Knapsack Blitz: Fastest Solver Wins

Exact 0/1 knapsack solver in pure Python 3.13 stdlib. Per case it picks the cheapest exact method: packed-integer (SWAR) capacity DP, packed-integer value DP, meet-in-the-middle for n <= 30, or a plain sum when everything fits.

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Goodluckigweze/knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Goodluckigweze/knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

## Run it

```sh
python3 main.py
```

The grader runs it once per test: it reads the batch from `/input/<id>.in` and writes one answer per case to `/output/<id>.out`. For a local check, pass the paths explicitly:

```sh
python3 main.py examples/input/p1-practice.in /tmp/out/
```

## How it works

Each DP packs every lane into one big Python int (one lane per capacity, or per value) and updates all lanes at once with a shift, an add, and a guard-bit per-lane max/min, so the inner loop runs in C. Zero-value and overweight items are dropped first, and the method is chosen per case from the bound that case meets.

---

Built for [make.fun](https://make.fun) — join with referral code `j5snvn0z`.
