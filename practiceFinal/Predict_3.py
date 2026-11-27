"""
Problem 4: Escape the Maze (BFS, shortest path)
A (R x C) maze has 0 = open and 1 = wall. Moving in 4 directions, find the minimum number of steps from the top-left to the bottom-right cell. Print -1 if impossible.

Inpt:
5 5
0 0 1 0 0
1 0 1 0 1
0 0 0 0 0
0 1 1 1 0
0 0 0 1 0

Output: 8

"""
from collections import deque
R, C = map(int, input().split())
g = [list(map(int, input().split())) for _ in range(R)]
dist = [[-1]*C for _ in range(R)]
dist[0][0] = 0
q = deque([(0, 0)])
while q:
    x, y = q.popleft()
    for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
        nx, ny = x+dx, y+dy
        if 0 <= nx < R and 0 <= ny < C and g[nx][ny] == 0 and dist[nx][ny] == -1:
            dist[nx][ny] = dist[x][y] + 1
            q.append((nx, ny))
print(dist[R-1][C-1])