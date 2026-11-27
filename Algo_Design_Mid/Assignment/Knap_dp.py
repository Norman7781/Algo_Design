# 6611201 
# Aung Kaung Myat 
# 543 

import sys
import time 
sys.setrecursionlimit(10000)

items, C = map(int, input().split())
w = list(map(int, input().split()))
v = list(map(int, input().split()))
calls = 0

mem = [0] * (C + 1)
reachable = {0}
timer = time.process_time()

for i in range(items):
    new_reachable = reachable.copy()
    for capacity in reachable:
        if capacity + w[i] <= C:
            calls += 1
            new_capacity = capacity + w[i]
            mem[new_capacity] = max(mem[new_capacity], mem[capacity] + v[i])
            new_reachable.add(new_capacity)
    reachable = new_reachable

print(mem[C])
timer = time.process_time() - timer
print(f"Time: {timer:.6f}s")
print("function calls:", calls)