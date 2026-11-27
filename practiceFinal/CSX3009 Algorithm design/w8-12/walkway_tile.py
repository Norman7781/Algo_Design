import sys
tile_lengths = list(map(int, input().split()))
L = int(input())

dp = [sys.maxsize] * (L + 1)
dp[0] = 0  

for i in range(1, L + 1):
    for tile in tile_lengths:
        if i >= tile:
            dp[i] = min(dp[i], dp[i - tile] + 1)

print(dp[L])
