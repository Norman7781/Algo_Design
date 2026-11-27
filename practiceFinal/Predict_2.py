"""
Problem 2: Robot Delivery Path (UCS)
Your problem is correct (output 6). Here is a grid version:
A robot moves up/down/left/right on an n x m grid. Entering a cell costs the number in that cell (the start cell is free). Find the minimum cost from the top-left to the bottom-

Input :
3 3
1 3 1
1 5 1
4 2 1

Output: 6 (path: 3 + 1 + 1 + 1)

"""

import heapq
n, m = map(int, input().split())
g = [list(map(int, input().split())) for _ in range(n)]
INF = float('inf')
dist = [[INF]*m for _ in range(n)]
dist[0][0] = 0
pq = [(0, 0, 0)]
while pq:
    d, x, y = heapq.heappop(pq)
    if (x, y) == (n-1, m-1):
        print(d); break
    if d > dist[x][y]:
        continue
    for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
        nx, ny = x+dx, y+dy
        if 0 <= nx < n and 0 <= ny < m:
            nd = d + g[nx][ny]
            if nd < dist[nx][ny]:
                dist[nx][ny] = nd
                heapq.heappush(pq, (nd, nx, ny))