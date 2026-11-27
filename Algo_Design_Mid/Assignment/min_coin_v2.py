#6611201 
#Aung Kaung Myat 
#543 

import time 
import sys
sys.setrecursionlimit(100000)

C = list(map(int,input().split()))
n = int(input())

minCoin = [None] * (n + 1)
timer = time.process_time()
def minChange(n, C):
    if minCoin[n] is not None:
        return minCoin[n]
    if n == 0:
        return 0
    v = float('inf')
    for each in C:
        if each <= n:
            v = min (minChange(n - each, C) + 1, v )
    minCoin[n] = v
    return v 
result = minChange(n, C)
timer = time.process_time() - timer
print(result)
print(f"Time: {timer:.6f}s")