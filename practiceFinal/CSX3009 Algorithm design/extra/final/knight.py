from collections import deque

def knight_moves(start, end):
    moves = [(-2,-1),(-2,1),(-1,-2),(-1,2),(1,-2),(1,2),(2,-1),(2,1)]
    start = (ord(start[0]) - 97, int(start[1]) - 1)
    end = (ord(end[0]) - 97, int(end[1]) - 1)
    
    queue = deque([(start[0], start[1], 0)])
    visited = set([start])
    
    while queue:
        x, y, dist = queue.popleft()
        if (x, y) == end:
            return dist
        for dx, dy in moves:
            nx, ny = x + dx, y + dy
            if 0 <= nx < 8 and 0 <= ny < 8 and (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append((nx, ny, dist + 1))


T = int(input())
for _ in range(T):
    start, end = input().split()
    print(knight_moves(start, end))



# from collections import deque

# # Possible knight moves (x, y coordinates)
# moves = [(-2, -1), (-1, -2), (1, -2), (2, -1), (2, 1), (1, 2), (-1, 2), (-2, 1)]

# # Function to check if a position is within the chessboard boundaries
# def is_valid(x, y):
#     return 1 <= x <= 8 and 1 <= y <= 8

# def min_knight_moves(start_x, start_y, end_x, end_y):
#     # If the start and end are the same, no moves are needed
#     if (start_x, start_y) == (end_x, end_y):
#         return 0
    
#     # BFS setup
#     queue = deque([(start_x, start_y, 0)])  # (x, y, moves)
#     visited = [[False for _ in range(9)] for _ in range(9)]  # 8x8 chessboard
#     visited[start_x][start_y] = True
    
#     # BFS loop
#     while queue:
#         x, y, moves_count = queue.popleft()
        
#         # Explore all 8 possible moves for the knight
#         for dx, dy in moves:
#             new_x, new_y = x + dx, y + dy
            
#             if is_valid(new_x, new_y) and not visited[new_x][new_y]:
#                 # Check if we reached the target position
#                 if (new_x, new_y) == (end_x, end_y):
#                     return moves_count + 1
                
#                 # Mark the new position as visited and add it to the queue
#                 visited[new_x][new_y] = True
#                 queue.append((new_x, new_y, moves_count + 1))
    
#     return -1  # Should never happen if the input is valid

# # Input reading
# start_x, start_y = map(int, input().split())
# end_x, end_y = map(int, input().split())

# # Output the result of the BFS
# print(min_knight_moves(start_x, start_y, end_x, end_y))
