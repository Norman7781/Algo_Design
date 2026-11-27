#6611201
#Aung Kaung Myat 
#543

import time

revenue = list(map(int, input().split()))

minRod = [None] * (len(revenue) + 1)
def maxRevenue(L):
    if minRod[L] is not None:
        return minRod[L]
    if L == 0:
        return 0
    v = float('-inf')
    for i in range(L):
        v = max(maxRevenue(L - i - 1) + revenue[i], v)
    minRod[L] = v
    return v

timer = time.process_time()
print(maxRevenue(len(revenue)))
timer = time.process_time() - timer
print(f"Time: {timer:.6f}s")

