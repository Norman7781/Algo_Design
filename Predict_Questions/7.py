"""
🎯 Problem 7: Job Assignment

Topic: DP (Bitmask)

Each worker can perform tasks with different times.
Assign each task to exactly one worker to minimize total time.

Input
3
2 1 2
9 8 1
1 1 1

4

"""

def min_assign(cost):
    n = len(cost)
    dp = [float('inf')] * (1 << n)
    dp[0] = 0
    for mask in range(1 << n):
        i = bin(mask).count('1')
        if i >= n: continue
        for j in range(n):
            if not (mask & (1 << j)):
                dp[mask | (1 << j)] = min(dp[mask | (1 << j)], dp[mask] + cost[i][j])
    return dp[(1 << n) - 1]

n = int(input())
cost = [list(map(int, input().split())) for _ in range(n)]
print(min_assign(cost))
