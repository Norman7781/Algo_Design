"""
Problem 7: The Wall-Breaker Knight (BFS on an extended state)
The knight must cross a dungeon grid of R rows and C columns from the top-left cell to the
bottom-right cell. '.' is open floor and '#' is a stone wall. He moves up/down/left/right, one
cell per move. He carries a magic hammer that can smash AT MOST ONE wall in the whole trip
(walking into a wall cell with the hammer costs one move like any other and turns it to floor).
Find the minimum number of moves, or -1 if the exit cannot be reached.
(The start and the exit cells are always '.')

Input
Line 1: R C, 1 <= R, C <= 500.
Line 2 to R+1: a string of C characters, each '.' or '#'.

Output
A single integer.

Input          Output
3 3
...
.#.            4
...

3 3
.#.
.#.            4
.#.

3 3
.#.
###            -1
.#.

1 1
.              0
"""
from collections import deque
R, C = map(int, input().split())
g = [input().strip() for _ in range(R)]

dist = [[[-1, -1] for _ in range(C)] for _ in range(R)]   # dist[r][c][hammer_used]
dist[0][0][0] = 0
q = deque([(0, 0, 0)])
while q:
    r, c, u = q.popleft()
    for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < R and 0 <= nc < C:
            nu = u + (g[nr][nc] == '#')
            if nu <= 1 and dist[nr][nc][nu] == -1:
                dist[nr][nc][nu] = dist[r][c][u] + 1
                q.append((nr, nc, nu))
ans = [d for d in dist[R-1][C-1] if d != -1]
print(min(ans) if ans else -1)
