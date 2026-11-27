new_w = []
new_v = []
for i in range(items):
    k = 1
    remaining = count[i]
    while remaining > 0:
        take = min(k, remaining)
        new_w.append(w[i] * take)
        new_v.append(v[i] * take)
        remaining -= take
        k *= 2

dp = [0] * (C + 1)
for i in range(len(new_w)):
    for cap in range(C, new_w[i] - 1, -1):
        dp[cap] = max(dp[cap], dp[cap - new_w[i]] + new_v[i])
print(dp[C])