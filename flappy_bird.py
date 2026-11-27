# Aung Kaung Myat 
# 6611201
# 543

from collections import deque

H, T = map(int, input().split())

grid = [list(map(int, input().split())) for _ in range(T)]

# Height changes the bird can make between two intervals:
# down one step, stay, or up one step.
MOVES = (-1, 0, 1)


def can_pass(start_height):
    # No intervals at all means any starting height works.
    if T == 0:
        return True

    # The starting cell in interval 0 must be free.
    if grid[0][start_height] != 0:
        return False

    # Each state is (interval, height). The BFS begins at interval 1,
    # so no move is made before the first cell is checked.
    queue = deque([(1, start_height)])
    seen = {(1, start_height)}

    while queue:
        interval, height = queue.popleft()

        # Reached interval T, so every obstacle has been passed.
        if interval == T:
            return True

        for move in MOVES:
            new_height = height + move
            state = (interval + 1, new_height)

            # Must stay on screen.
            if not (0 <= new_height < H):
                continue
            # Must not hit an obstacle in the current interval.
            if grid[interval][new_height] != 0:
                continue
            # Skip states that were already added.
            if state in seen:
                continue

            seen.add(state)
            queue.append(state)

    return False


# Try every starting height from bottom to top and print the first valid one.
for start in range(H):
    if can_pass(start):
        print(start + 1)
        break

"""
I use BFS to test each possible starting height on its own.
A state is a pair (interval, height). I first check that the
starting cell in interval 0 is free, then start the BFS at
interval 1 so that no move happens before the first cell.
From every state the bird can go down one step, stay at the
same height, or go up one step. These three moves are tried in
 a loop. A new state is queued only if the new height is on the
 screen, the cell in the current interval has no obstacle, and
 the state has not been visited before.

If any state reaches interval T, the bird has passed all the
obstacles, so that starting height is valid.

The starting heights are tried from bottom to top. Since the
problem guarantees only one solution, I print the first height
that succeeds.
"""
