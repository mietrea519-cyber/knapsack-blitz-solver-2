#!/usr/bin/env python3
"""Exact 0/1 knapsack solver for the make.fun "0/1 Knapsack Blitz" bounty.

Reads one batch of cases from /input/<id>.in and writes one answer per
case to /output/<id>.out. Python 3.13, standard library only.

Per case the solver picks the cheapest exact method the case's bounds
allow: the all-fit sum, meet-in-the-middle (n <= 30), a DP over capacity,
or a DP over value. The DPs update whole rows with map(max/min, ...) so
the inner loop runs at C speed instead of in Python bytecode.
"""

import os
from bisect import bisect_right

INF = 1 << 62


def dp_capacity(items, W):
    """Max value for each capacity 0..W; answer is dp[W]."""
    dp = [0] * (W + 1)
    for w, v in items:
        # dp[c] = max(dp[c], dp[c - w] + v) for c >= w, computed from the
        # pre-update row: shifted[i] holds dp[i] + v for capacity i + w.
        shifted = [x + v for x in dp[:W + 1 - w]]
        dp[w:] = list(map(max, dp[w:], shifted))
    return dp[W]


def dp_value(items, W, total_v):
    """Min weight for each value 0..total_v; answer is the largest value
    whose min weight fits in W."""
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        shifted = [x + w for x in dp[:total_v + 1 - v]]
        dp[v:] = list(map(min, dp[v:], shifted))
    for val in range(total_v, -1, -1):
        if dp[val] <= W:
            return val
    return 0


def meet_in_middle(items, W):
    """Exact meet-in-the-middle for n <= 30."""
    half = len(items) // 2
    left = items[:half]
    right = items[half:]

    def subsets(part):
        res = [(0, 0)]
        for w, v in part:
            res += [(sw + w, sv + v) for sw, sv in res if sw + w <= W]
        return res

    a = subsets(left)
    b = subsets(right)
    b.sort()
    # Prune b to its Pareto frontier: increasing weight, strictly
    # increasing value, so bisect finds the best partner for any budget.
    bw = []
    bv = []
    best = -1
    for w, v in b:
        if v > best:
            best = v
            bw.append(w)
            bv.append(v)
    ans = 0
    for w, v in a:
        i = bisect_right(bw, W - w) - 1
        if i >= 0:
            tot = v + bv[i]
            if tot > ans:
                ans = tot
    return ans


def solve_case(items, W):
    # Only items that fit can be used; value-0 items never change the max.
    usable = [(w, v) for w, v in items if w <= W and v > 0]
    n = len(usable)
    if n == 0 or W == 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in usable:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    # Cell counts the two DPs would touch (None when the bound is missed).
    nW = n * W
    nV = n * total_v
    cap_cost = nW if nW <= 2_000_000 else None
    val_cost = nV if nV <= 2_000_000 else None
    if n <= 30:
        # Meet-in-the-middle enumerates ~2**(n/2) subsets per half; take
        # it when neither DP is clearly cheaper. (When neither DP bound
        # holds, the contract guarantees n <= 30, so this is the method.)
        mitm = 1 << (n // 2 + 1)
        dp_costs = [c for c in (cap_cost, val_cost) if c is not None]
        if not dp_costs or mitm <= min(dp_costs):
            return meet_in_middle(usable, W)
    if cap_cost is not None and (val_cost is None or cap_cost <= val_cost):
        return dp_capacity(usable, W)
    if val_cost is not None:
        return dp_value(usable, W, total_v)
    return meet_in_middle(usable, W)


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = [nm for nm in os.listdir(in_dir) if not nm.startswith(".")]
    in_path = os.path.join(in_dir, names[0])
    stem = os.path.splitext(names[0])[0]
    with open(in_path, "rb") as f:
        nums = list(map(int, f.read().split()))
    idx = 0
    t = nums[0]
    idx = 1
    answers = []
    for _ in range(t):
        n = nums[idx]
        W = nums[idx + 1]
        idx += 2
        items = []
        for _ in range(n):
            items.append((nums[idx], nums[idx + 1]))
            idx += 2
        answers.append(str(solve_case(items, W)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        if answers:
            f.write("\n".join(answers))
            f.write("\n")


if __name__ == "__main__":
    main()
