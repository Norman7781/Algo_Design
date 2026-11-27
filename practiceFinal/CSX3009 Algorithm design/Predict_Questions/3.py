"""
Forest Fire Spread

Topic: BFS (Flood Fill)

Each 1 represents a burning tree.
Find the largest connected fire area (connected 4 directions).

Input
5 6
1 1 0 0 0 1
1 0 0 1 1 1
0 0 1 1 0 0
0 1 1 0 0 0
0 0 0 1 1 1


6


"""

from collections import deque
M, N = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(M)]

def bfs(i, j):
    q = deque([(i, j)])
    grid[i][j] = 0
    size = 1
    while q:
        x, y = q.popleft()
        for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
            nx, ny = x+dx, y+dy
            if 0<=nx<M and 0<=ny<N and grid[nx][ny]==1:
                grid[nx][ny]=0
                q.append((nx, ny))
                size += 1
    return size

max_fire = 0
for i in range(M):
    for j in range(N):
        if grid[i][j] == 1:
            max_fire = max(max_fire, bfs(i, j))
print(max_fire)
