import heapq

def ucs(grid):
    rows, cols = len(grid), len(grid[0])
    min_cost = [[float('inf')] * cols for _ in range(rows)]
    min_cost[0][0] = 0
    
    priority_queue = [(0, (0, 0))]  # (cost, (x, y))
    
    while priority_queue:
        current_cost, (x, y) = heapq.heappop(priority_queue)
        
        # If we reached the target cell
        if (x, y) == (rows - 1, cols - 1):
            return current_cost
        
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < rows and 0 <= ny < cols:
                new_cost = current_cost + grid[nx][ny]
                if new_cost < min_cost[nx][ny]:
                    min_cost[nx][ny] = new_cost
                    heapq.heappush(priority_queue, (new_cost, (nx, ny)))

    return -1  # If target is unreachable


# Test Cases for UCS
if __name__ == "__main__":
    grid1 = [
        [1, 3, 1],
        [1, 5, 1],
        [4, 2, 1]
    ]
    print(f"Minimum cost for grid1: {ucs(grid1)}")  # Expected output: 7

    grid2 = [
        [1, 2, 3],
        [4, 8, 2],
        [1, 5, 3]
    ]
    print(f"Minimum cost for grid2: {ucs(grid2)}")  # Expected output: 8

    grid3 = [
        [10, 15, 20],
        [5, 8, 12],
        [3, 4, 5]
    ]
    print(f"Minimum cost for grid3: {ucs(grid3)}")  # Expected output: 18
