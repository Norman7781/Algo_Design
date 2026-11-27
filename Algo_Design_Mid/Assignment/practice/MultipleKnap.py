# capacities = [C1, C2, ..., Cm]
m = len(capacities)
# dp[c1][c2]...[cm] -> too expensive for many bags, so usually solved with:
# 1) 2 bags -> 2D DP
# 2) many bags -> greedy / ILP / branch-and-bound in practice

# Example: 2 bags
C1, C2 = capacities
dp = [[0] * (C2 + 1) for _ in range(C1 + 1)]
for i in range(items):
    for c1 in range(C1, -1, -1):
        for c2 in range(C2, -1, -1):
            if w[i] <= c1:
                dp[c1][c2] = max(dp[c1][c2], dp[c1 - w[i]][c2] + v[i])
            if w[i] <= c2:
                dp[c1][c2] = max(dp[c1][c2], dp[c1][c2 - w[i]] + v[i])
print(dp[C1][C2])