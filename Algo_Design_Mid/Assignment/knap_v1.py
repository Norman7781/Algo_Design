#6611201 
#Aung Kaung Myat 
# 543 

import sys 
import time

sys.setrecursionlimit(10000) 

N,M = map(int, input().split())
w = list(map(int, input().split()))
v = list(map(int, input().split()))

x = [0] * N
calls = 0

timer = time.process_time()
def combo(i):
    global calls
    calls += 1
    if i == N:
        sw = sv = 0
        for j in range(N):
            if x[j] == 1:
                sw += w[j]
                sv += v[j]
        if sw > M :
            return -1
        else :
            return sv
    else : 
        x[i] = 0
        a = combo(i+1)
        x[i] = 1
        b = combo(i+1)
        return max(a,b)
    
print(combo(0))
timer = time.process_time() - timer
print(f"Time: {timer:.6f}s")
print("function calls:", calls) 