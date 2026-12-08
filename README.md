# 0/1 Knapsack Blitz — Fastest Exact Solver

[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/c/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/mietrea519-cyber/knapsack-blitz-solver-2/rank.svg)](https://make.fun/c/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/mietrea519-cyber/knapsack-blitz-solver-2/reward.svg)](https://make.fun/c/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Entry for the [0/1 Knapsack Blitz: Fastest Solver Wins](https://make.fun/c/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) bounty on make.fun.

## What it does

`main.py` is an exact 0/1 knapsack solver in Python 3.13, standard library
only. It reads a batch of cases from `/input/<id>.in` and writes one
maximum-value answer per case to `/output/<id>.out`.

For every case it picks the cheapest exact method the case's bounds allow:

- **All fit** — when every usable item's total weight is at most the
  capacity, the answer is their total value.
- **Meet-in-the-middle** — for 30 or fewer usable items, with a pruned
  Pareto frontier and binary search.
- **DP over capacity** — when `n × W ≤ 2,000,000`, updating whole rows with
  `map(max, ...)` so the inner loop runs at C speed.
- **DP over value** — when `n × total value ≤ 2,000,000`, tracking the
  minimum weight for each achievable value.

## Local check

The four public examples in the kit all pass, and the solver was
differential-tested against brute force (600 random small cases), a textbook
DP (120 cases) and an independent value-DP (60 cases) with zero mismatches.
On stress shapes mirroring the hidden tests (15,000-item all-fit batches,
20,000 items at W = 60, meet-in-the-middle at n = 30, 500-item value-DP
cases) it runs in 3–135 ms locally per case.

## License

0BSD — see [LICENSE](LICENSE).
