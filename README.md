# 0/1 Knapsack Blitz — Fastest Solver Wins

An exact 0/1 knapsack solver in Python 3.13 (standard library only), written for the [0/1 Knapsack Blitz bounty](https://make.fun/c/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) on make.fun.

![Bounty](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)
![Rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/mietrea519-cyber/knapsack-blitz-solver-2/rank.svg)
![Reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/mietrea519-cyber/knapsack-blitz-solver-2/reward.svg)

## How it works

`main.py` reads the batch from `/input/<id>.in` and writes one answer per case to `/output/<id>.out`. For each case it picks the cheapest exact method among the four bounds the competition guarantees:

- every usable item fits — their total value;
- `n ≤ 34` — meet in the middle (Pareto-pruned subsets + binary search);
- `n × W` small — DP over capacities (list-comprehension rows, C-speed `max`);
- `n × total value` small — DP over values (lightest weight per value).

Anything else falls back to a Pareto-frontier build. All methods are exact; the solver was verified against brute force on hundreds of random small cases with zero mismatches, passes all 4 public examples, and runs the worst hidden-test shapes locally in 3–135 ms against 1.5–1.6 s caps.

## Run it

```sh
python3 main.py   # with /input/<id>.in mounted, writes /output/<id>.out
```
