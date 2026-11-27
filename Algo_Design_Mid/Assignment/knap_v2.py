# 6611201 
# Aung Kaung Myat 
# 543

import sys
import time

sys.setrecursionlimit(10000)

N,M = map(int, input().split())
w = list(map(int, input().split()))
v = list(map(int, input().split()))
calls = 0

timer = time.process_time()
def MaxVal(i,C):
    global calls
    calls += 1
    if i == N:
        return 0
    else:
        skip = MaxVal(i+1,C)
        if w[i] <= C:
            take = v[i] + MaxVal(i+1,C-w[i])
        else:
            take = -1 
        return max(skip,take)
    
print(MaxVal(0,M))
timer = time.process_time() - timer
print(f"Time: {timer:.6f}s")
print(calls)