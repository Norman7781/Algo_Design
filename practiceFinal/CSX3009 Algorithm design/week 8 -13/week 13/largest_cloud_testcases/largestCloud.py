# Problem: Largest Cloud (BFS version)

from collections import deque

def bfs(grid, visited, start_r, start_c, M, N):
    directions = [(-1,0), (1,0), (0,-1), (0,1)]  # up, down, left, right
    queue = deque([(start_r, start_c)])
    visited[start_r][start_c] = True
    size = 1

    while queue:
        r, c = queue.popleft()
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < M and 0 <= nc < N and not visited[nr][nc] and grid[nr][nc] == 1:
                visited[nr][nc] = True
                queue.append((nr, nc))
                size += 1

    return size


def largest_cloud(M, N, grid):
    visited = [[False] * N for _ in range(M)]
    max_size = 0

    for i in range(M):
        for j in range(N):
            if grid[i][j] == 1 and not visited[i][j]:
                cloud_size = bfs(grid, visited, i, j, M, N)
                max_size = max(max_size, cloud_size)

    return max_size


# ---------- Input / Output ----------
if __name__ == "__main__":
    # Example:
    # 4 6
    # 0 1 0 0 0 0
    # 1 1 1 0 0 0
    # 0 0 1 0 1 1
    # 0 0 1 0 1 0

    M, N = map(int, input().split())
    grid = []
    for _ in range(M):
        grid.append(list(map(int, input().split())))

    print(largest_cloud(M, N, grid))
