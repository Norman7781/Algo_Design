# 6611201
# Aung Kaung Myat
# 543

import sys
from collections import deque

def main():
    d = sys.stdin.read().split()
    m, n = int(d[0]), int(d[1])
    g = [[int(d[2 + i * n + j]) for j in range(n)] for i in range(m)]
    q = deque()
    healthy = 0
    for i in range(m):
        for j in range(n):
            if g[i][j] == 2:
                q.append((i, j, 0))
            elif g[i][j] == 1:
                healthy += 1
    t = 0
    while q:
        i, j, t = q.popleft()
        for a, b in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
            if 0 <= a < m and 0 <= b < n and g[a][b] == 1:
                g[a][b] = 2
                healthy -= 1
                q.append((a, b, t + 1))
    print(t if healthy == 0 else -1)

main()
