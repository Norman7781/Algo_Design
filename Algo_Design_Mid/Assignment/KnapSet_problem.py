#ID: 6611201
#Name: Aung Kaung Myat
#Section: 543
#Assignment: 0-1 Knapsack Problem 

import sys

data = sys.stdin.read().split()
idx = 0
N = int(data[idx]); idx += 1
W = int(data[idx]); idx += 1

v = [0] * N
w = [0] * N
for i in range(N):
    v[i] = int(data[idx]); idx += 1
    w[i] = int(data[idx]); idx += 1

dp = [[0] * (W + 1) for _ in range(N + 1)]

for i in range(1, N + 1):
    for j in range(W + 1):
        dp[i][j] = dp[i - 1][j]
        if w[i - 1] <= j:
            dp[i][j] = max(dp[i][j], dp[i - 1][j - w[i - 1]] + v[i - 1])

print(dp[N][W])