"""0/1 Knapsack Blitz solver.

Reads the single batch file from /input/<id>.in and writes one answer per
case to /output/<id>.out.  Exact, standard library only.

Per case the cheapest exact method is picked from the four bounds the
competition guarantees:
  * every usable item fits  -> their total value
  * n <= 34                 -> meet in the middle
  * n * W small              -> DP over capacities
  * n * total value small    -> DP over values
Anything else falls back to a Pareto-frontier build (correct, just slower).
"""

import os
from bisect import bisect_right

INF = 10 ** 19


def _dp_cap(items, W):
    """DP over capacities.  Cost is n * W list cells."""
    dp = [0] * (W + 1)
    for w, v in items:
        shifted = [x + v for x in dp[: W + 1 - w]]
        dp = dp[:w] + list(map(max, dp[w:], shifted))
    return dp[W]


def _dp_val(items, tot_v, W):
    """DP over values: dp[x] = lightest weight reaching value x."""
    dp = [INF] * (tot_v + 1)
    dp[0] = 0
    for w, v in items:
        shifted = [x + w for x in dp[: tot_v + 1 - v]]
        dp = dp[:v] + list(map(min, dp[v:], shifted))
    best = 0
    for x in range(tot_v, -1, -1):
        if dp[x] <= W:
            best = x
            break
    return best


def _pareto_subsets(items):
    """All subset (weight, value) pairs, pruned to non-dominated ones,
    sorted by weight with strictly increasing value."""
    out = [(0, 0)]
    for w, v in items:
        merged = out + [(a + w, b + v) for a, b in out]
        merged.sort()
        pruned = []
        best_v = -1
        for a, b in merged:
            if b > best_v:
                pruned.append((a, b))
                best_v = b
        out = pruned
    return out


def _mitm(items, W):
    """Meet in the middle for small n."""
    half = len(items) // 2
    left = _pareto_subsets(items[:half])
    right = _pareto_subsets(items[half:])
    r_w = [a for a, _ in right]
    r_v = [b for _, b in right]
    best = 0
    for a, b in left:
        if a > W:
            continue
        i = bisect_right(r_w, W - a) - 1
        if i >= 0 and b + r_v[i] > best:
            best = b + r_v[i]
    return best


def _pareto(items, W):
    """Frontier build, used only when no bound's fast method applies."""
    frontier = [(0, 0)]
    for w, v in items:
        cand = [(a + w, b + v) for a, b in frontier if a + w <= W]
        merged = sorted(frontier + cand)
        pruned = []
        best_v = -1
        for a, b in merged:
            if b > best_v:
                pruned.append((a, b))
                best_v = b
        frontier = pruned
    return frontier[-1][1] if frontier else 0


def solve_case(n, W, items):
    usable = [(w, v) for w, v in items if w <= W]
    n = len(usable)
    if n == 0 or W == 0:
        return 0
    tot_w = 0
    tot_v = 0
    for w, v in usable:
        tot_w += w
        tot_v += v
    if tot_w <= W:
        return tot_v
    # cheapest applicable method wins
    best_cost = None
    best_fn = None
    if n <= 34:
        best_cost = 1 << (n // 2 + 1)
        best_fn = lambda: _mitm(usable, W)
    if W <= 2_000_000 and n * W <= 2_000_000:
        c = n * (W + 1)
        if best_cost is None or c < best_cost:
            best_cost = c
            best_fn = lambda: _dp_cap(usable, W)
    if tot_v <= 2_000_000 and n * tot_v <= 2_000_000:
        c = n * (tot_v + 1)
        if best_cost is None or c < best_cost:
            best_cost = c
            best_fn = lambda: _dp_val(usable, tot_v, W)
    if best_fn is not None:
        return best_fn()
    return _pareto(usable, W)


def main():
    in_dir = "/input"
    names = [x for x in os.listdir(in_dir) if x.endswith(".in")]
    names.sort()
    in_path = os.path.join(in_dir, names[0])
    case_id = names[0][:-3]
    nums = list(map(int, open(in_path).read().split()))
    pos = 0
    t = nums[pos]
    pos += 1
    answers = []
    for _ in range(t):
        n = nums[pos]
        W = nums[pos + 1]
        pos += 2
        items = []
        for _ in range(n):
            items.append((nums[pos], nums[pos + 1]))
            pos += 2
        answers.append(str(solve_case(n, W, items)))
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", case_id + ".out"), "w") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
