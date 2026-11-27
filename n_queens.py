# 6611201
# Aung Kaung Myat
# 543

import copy
import collections

class state():
    def __init__(self, n):
        self.queen = [-1] * n
        self.column = 0

def printqueens(Q):
    n = len(Q)
    board = [['.'] * n for _ in range(n)]
    for i in range(n):
        board[i][Q[i]] = 'Q'
    for row in board:
        for col in row:
            print(col, end=' ')
        print()

def conflict(Q, row, col):
    for r in range(row):
        if Q[r] == col or abs(Q[r] - col) == abs(r - row):
            return True
    return False


def is_safe(Q, row, col):
    return not conflict(Q, row, col)


def get_next_state(current):
    n = len(current.queen)
    column = current.column
    next_state = []
    if column == n:
        return next_state
    for col in range(n):
        if is_safe(current.queen, column, col):
            free_space = copy.deepcopy(current.queen)
            free_space[column] = col
            new_state = state(n)
            new_state.queen = free_space
            new_state.column = column + 1
            next_state.append(new_state)
    return next_state


def solve_n_queens(n):
    q = collections.deque()
    solutions = []
    start = state(n)
    q.append(start)
    while q:
        current = q.popleft()
        column = current.column
        if column == n:
            solutions.append(copy.deepcopy(current.queen))
            continue
        for next_s in get_next_state(current):
            q.append(next_s)
    return solutions


if __name__ == "__main__":
    N = int(input("Enter N: "))
    solutions = solve_n_queens(N)
    if solutions:
        printqueens(solutions[0])
    else:
        print("No solution exists...")