# 6611201
# Aung Kaung Myat
# 543
import sys
sys.path.append('/Users/norman/Documents')
from state import State
from collections import deque

M, N = map(int, input().split())
entrance_row, entrance_col = map(int, input().split())
exit_row, exit_col = map(int, input().split())
maze = []

for i in range(M):
    maze.append(list(map(int, input().split())))

visited = [[False for _ in range(N)] for _ in range(M)]

directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

def is_valid(row, col):
    return 0 <= row < M and 0 <= col < N and maze[row][col] == 0 and not visited[row][col]

def get_next_states(s):
    next_states = []
    for dr, dc in directions:
        new_row, new_col = s.row + dr, s.col + dc
        if is_valid(new_row, new_col):
            next_state = State(new_row, new_col)
            next_state.step = s.step + 1
            next_states.append(next_state)
    return next_states

def bfs(start):
    queue = deque([start])
    visited[start.row][start.col] = True
    while queue:
        current = queue.popleft()
        if (current.row, current.col) == (exit_row, exit_col):
            return current
        for next_state in get_next_states(current):
            visited[next_state.row][next_state.col] = True
            queue.append(next_state)
    return None

goal = bfs(State(entrance_row, entrance_col))
print("Step:", goal.step)