"""
Problem 8: Cargo Loading (Branch and Bound, 0/1 Knapsack)
A truck holds weight W. There are n ≤ 30 items, each with a weight and a value. Choose items to maximize total value without exceeding W. Use a bounding function to prune.

Input:
3 50
10 60
20 100
30 120

Output: 220

"""
import heapq
n, W = map(int, input().split())
items = sorted([tuple(map(int, input().split())) for _ in range(n)],
               key=lambda t: t[1]/t[0], reverse=True)   # best value/weight first

def bound(i, w, v):                      # upper bound = fractional knapsack
    b = v
    while i < n and w + items[i][0] <= W:
        w += items[i][0]; b += items[i][1]; i += 1
    if i < n:
        b += (W - w) * items[i][1] / items[i][0]
    return b

best = 0
pq = [(-bound(0, 0, 0), 0, 0, 0)]        # best-first: highest bound first
while pq:
    nb, i, w, v = heapq.heappop(pq)
    if -nb <= best or i == n:            # PRUNE
        continue
    if w + items[i][0] <= W:             # branch: take item i
        nv = v + items[i][1]
        best = max(best, nv)
        b = bound(i+1, w + items[i][0], nv)
        if b > best: heapq.heappush(pq, (-b, i+1, w + items[i][0], nv))
    b = bound(i+1, w, v)                 # branch: skip item i
    if b > best: heapq.heappush(pq, (-b, i+1, w, v))
print(best)