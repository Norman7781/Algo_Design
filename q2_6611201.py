# 6611201
# Aung Kaung Myat
# 543

import sys
from collections import deque

def main():
    d = sys.stdin.read().split()
    n = int(d[0]); si, sj, pi, pj = map(int, d[1:5])
    dist = [[-1] * n for _ in range(n)]
    dist[si][sj] = 0
    q = deque([(si, sj)])
    moves = [(1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1)]
    while q:
        i, j = q.popleft()
        if (i, j) == (pi, pj):
            break
        for di, dj in moves:
            a, b = i + di, j + dj
            if 0 <= a < n and 0 <= b < n and dist[a][b] == -1:
                dist[a][b] = dist[i][j] + 1
                q.append((a, b))
    print(dist[pi][pj])

main()
