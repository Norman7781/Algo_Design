W = int(input())
k = int(input())

sacks = []
for _ in range(k):
    size, price = map(int, input().split())
    sacks.append((size, price))

# Initialize DP array
dp = [0] * (W + 1)

# Fill DP table
for i in range(1, W + 1):
    for size, price in sacks:
        if i >= size:
            dp[i] = max(dp[i], dp[i - size] + price)

print(dp[W])
