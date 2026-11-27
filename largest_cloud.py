# Aung Kaung Myat 
# 6611201
# 543

from collections import deque

M, N = map(int, input().split())

matrix = [list(map(int, input().split())) for _ in range(M)]

seen = [[False] * N for _ in range(M)]

# Four neighbours: down, up, right, left
STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def cloud_size(start_row, start_col):
    # Mark the starting pixel and count it as part of the cloud.
    queue = deque([(start_row, start_col)])
    seen[start_row][start_col] = True
    count = 1

    while queue:
        r, c = queue.popleft()

        for dr, dc in STEPS:
            nr, nc = r + dr, c + dc

            # Skip pixels outside the image.
            if not (0 <= nr < M and 0 <= nc < N):
                continue
            # Skip sky pixels and pixels already counted.
            if matrix[nr][nc] != 1 or seen[nr][nc]:
                continue

            seen[nr][nc] = True
            queue.append((nr, nc))
            count += 1

    return count


largest = 0

for row in range(M):
    for col in range(N):
        # A cloud pixel that hasn't been visited starts a new cloud.
        if matrix[row][col] == 1 and not seen[row][col]:
            largest = max(largest, cloud_size(row, col))

print(largest)


"""
Logic and Reasoning:
I go through every pixel in the matrix. When I reach a cloud
pixel (1) that has not been visited yet, it belongs to a new
cloud, so I start a BFS from it.

The BFS moves up, down, left, and right. Each connected cloud
pixel is marked as seen the moment it is added to the queue, so
no pixel is counted twice.

The count variable holds the number of pixels in each cloud.
After each BFS, I compare that size with largest, and at the end
largest is the size of the biggest cloud.

Running Time: O(M * N), since every pixel is visited at most once.
"""