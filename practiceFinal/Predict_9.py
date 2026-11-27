"""
Problem 9: The Dragon's Hoard (Branch & Bound - 0/1 knapsack with a huge capacity)
A thief finds N treasures. Treasure i weighs W_i and is worth V_i gold. His bag holds at most
CAP weight. Each treasure is taken whole or not at all. Find the maximum gold he can carry.
The capacity is far too large for a table indexed by weight, so use Branch & Bound.

Input
Line 1: CAP and N, 1 <= CAP <= 10^9, 1 <= N <= 40.
Line 2 to N+1: W V, 1 <= W, V <= 10^9.

Output
A single integer.

Input          Output
10 4
4 10
5 4            14
6 3
7 11

5 3
3 1
3 2            2
3 1

1000000000 3
600000000 7
500000000 5    13
400000000 6
"""
import sys
data = sys.stdin.read().split()
cap, n = int(data[0]), int(data[1])
items = [(int(data[2+2*i]), int(data[3+2*i])) for i in range(n)]
items.sort(key=lambda x: x[1] / x[0], reverse=True)     # best value-per-weight first
best = 0

def bound(i, room, val):                   # optimistic: fill rest fractionally
    for w, v in items[i:]:
        if w <= room:
            room -= w; val += v
        else:
            return val + (room * v) // w   # floor is safe: the true optimum is an integer
    return val

def dfs(i, room, val):
    global best
    best = max(best, val)
    if i == n or bound(i, room, val) <= best:   # PRUNE: cannot beat best
        return
    w, v = items[i]
    if w <= room:
        dfs(i + 1, room - w, val + v)      # take
    dfs(i + 1, room, val)                  # skip
dfs(0, cap, 0)
print(best)
