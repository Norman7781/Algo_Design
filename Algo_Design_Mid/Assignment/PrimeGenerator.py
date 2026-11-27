# Aung Kaung Myat
# 6611201
# 543

t = int(input())
for test in range(t):
    m, n = map(int, input().split())
    prime = [True] * (n - m + 1)
    if m == 1:
        prime[0] = False
    i = 2
    while i * i <= n:
        start = max(i * i, ((m + i - 1) // i) * i)
        for j in range(start, n + 1, i):
            prime[j - m] = False
        i += 1
    for i in range(len(prime)):
        if prime[i]:
            print(m + i)
    if test < t - 1:
        print()
