#name - Thant Si Thu Naing
#Id - 6611720
#section - 541

N,M = map(int, input().split())
W = []
V = []
for i in range(N):
    v,w = map(int, input().split())
    W.append(w); V.append(v)
dp = [[0]*(M+1) for i in range(N+1)]

def knapsack_dp():
    for i in range(1, N + 1):
        for j in range(1, M + 1):
            if W[i - 1] <= j:
                include_item = V[i - 1] + dp[i - 1][j - W[i - 1]]
                exclude_item = dp[i - 1][j]
                dp[i][j] = max(include_item, exclude_item)
            else:
                dp[i][j] = dp[i - 1][j]
    return dp[N][M]

knapsack_dp()
print(dp[N][M])
