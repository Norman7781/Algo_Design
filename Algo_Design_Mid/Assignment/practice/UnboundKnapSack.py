# 6611201 
# Aung Kaung Myat 
# 543 

import sys
import time
sys.setrecursionlimit(10000)

W = int(input())
k = int(input())
w = [0] * k
v = [0] * k
for i in range(k):
    w[i], v[i] = map(int, input().split())
calls = 0

mem = [0] * (W + 1)
timer = time.process_time()

for capacity in range(1, W + 1):
    for i in range(k):
        calls += 1
        if w[i] <= capacity:
            mem[capacity] = max(mem[capacity], mem[capacity - w[i]] + v[i])

print(mem[W])
timer = time.process_time() - timer
print(f"Time: {timer:.6f}s")
print("function calls:", calls)