import time

A = input()
B = input()

m = len(A)
n = len(B)

memo = {}

def LCS(i, j):
    global A, B, m, n
    if i == m or j == n:
        return 0
    if (i,j) in memo:
        return memo[i,j]
    
    if A[i] == B[j]:
        memo[i,j] = 1 + LCS(i+1, j+1)
    else:
        memo[i,j] = max(LCS(i+1,j), LCS(i, j+1))
    return memo[i,j]

start = time.time()
print(LCS(0,0))
end = time.time()
print("running time = ", end - start)