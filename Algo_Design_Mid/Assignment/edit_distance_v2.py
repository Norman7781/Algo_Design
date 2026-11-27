# 6611201 
# Aung Kaung Myat 
# 543 

import sys
import time
sys.setrecursionlimit(10000)

word1 = input()
word2 = input()
calls = 0

mem = {}
timer = time.process_time()
def EditDist(i, j):
    global calls
    calls += 1
    if i == len(word1):
        return len(word2) - j
    if j == len(word2):
        return len(word1) - i
    if (i,j) in mem:
        return mem[(i,j)]
    else:
        if word1[i] == word2[j]:
            result = EditDist(i+1, j+1)
        else:
            insert = 1 + EditDist(i, j+1)
            delete = 1 + EditDist(i+1, j)
            substitute = 1 + EditDist(i+1, j+1)
            result = min(insert, delete, substitute)
        mem[(i,j)] = result
        return result

print(EditDist(0,0))
timer = time.process_time() - timer
print(f"Time: {timer:.6f}s")
print("function calls:", calls)