from collections import deque

def modified_bfs(grid, start, target, max_power):
    rows, cols = len(grid), len(grid[0])
    queue = deque([(start[0], start[1], max_power, 0)])  # (x, y, remaining_power, steps)
    visited = set()  # To keep track of visited states

    while queue:
        x, y, power, steps = queue.popleft()

        # Check if we reached the target cell
        if (x, y) == target:
            return steps
        
        # Explore possible moves
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < rows and 0 <= ny < cols:
                new_power = power - 1  # Each move costs 1 power
                if new_power >= 0 and (nx, ny, new_power) not in visited:
                    visited.add((nx, ny, new_power))
                    queue.append((nx, ny, new_power, steps + 1))
    
    return -1  # If target is unreachable


# Test Cases for Modified BFS
if __name__ == "__main__":
    grid = [
        [0, 0, 0],
        [0, 1, 0],
        [0, 0, 0]
    ]
    start = (0, 0)
    target = (2, 2)
    max_power = 4
    print(f"Steps to reach target: {modified_bfs(grid, start, target, max_power)}")  # Expected output: 4

    grid2 = [
        [0, 0, 1],
        [0, 1, 0],
        [0, 0, 0]
    ]
    start2 = (0, 0)
    target2 = (2, 2)
    max_power2 = 3
    print(f"Steps to reach target2: {modified_bfs(grid2, start2, target2, max_power2)}")  # Expected output: -1

    grid3 = [
        [0, 0, 0],
        [0, 0, 0],
        [1, 1, 0]
    ]
    start3 = (0, 0)
    target3 = (2, 2)
    max_power3 = 5
    print(f"Steps to reach target3: {modified_bfs(grid3, start3, target3, max_power3)}")  # Expected output: 4
