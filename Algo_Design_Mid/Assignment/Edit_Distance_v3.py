# 6611201
# Aung Kaung Myat 
# 543

import sys 
import time
sys.setrecursionlimit(10000)

firstIndex = input()
secondIndex = input()
calls = 0 

n = len(firstIndex)
m = len(secondIndex)
mem = [[0] * (m + 1) for _ in range(n + 1)]

timer = time.process_time()

for i in range(n , -1, -1):
    for j in range(m, -1, -1):
        calls += 1
        if i == n :
            mem[i][j] = m - j
        elif j == m:
            mem[i][j] = n - i
        else:
            if firstIndex[i] == secondIndex[j]:
                mem[i][j] = mem[i + 1][j + 1]
            else:
                insert = 1 + mem[i][j + 1]
                delete = 1 + mem[i + 1][j]
                substitute = 1 + mem[i + 1][j + 1]
                mem[i][j] = min(insert, delete, substitute)

print(mem[0][0])
timer = time.process_time() - timer
print(f"Time: {timer:.6f}s")
print(f"Calls: {calls}")
