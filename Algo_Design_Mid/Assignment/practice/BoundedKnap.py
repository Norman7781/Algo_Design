# Bounded -> convert to 0/1 by duplicating each item c[i] times
new_w = []
new_v = []
for i in range(items):
    for _ in range(count[i]):
        new_w.append(w[i])
        new_v.append(v[i])

dp = [0] * (C + 1)
for i in range(len(new_w)):
    for cap in range(C, new_w[i] - 1, -1):   # backward = 0/1 behavior
        dp[cap] = max(dp[cap], dp[cap - new_w[i]] + new_v[i])
print(dp[C])