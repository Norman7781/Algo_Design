#name - Thant Si Thu Naing
#id - 6611720
#section - 541

import copy

n = int(input())

def conflict(Q,i, j):
    if Q[i] == Q[j] or abs(Q[i]-Q[j]) == abs(i-j):
        return True
    else:
        return False

class state():
    def __init__(self,n):
        self.q_list = [-1] * n # create a list of size n
        self.col = 0   # column

def valid(Q, col, row):
    q = Q[:]
    q[col] = row
    for i in range(col):
        if conflict(q, i, col):
            return False
    return True

def successor(s):
    succ = []
    for r in range(n):
        if valid(s.q_list, s.col, r):
            next_state = copy.deepcopy(s)
            next_state.q_list[next_state.col] = r
            next_state.col += 1
            succ.append(next_state)
    return succ

def printQueens(Q):
    n = len(Q)
    board = [['.']*n for _ in range(n)]
    for j in range(n):
        board[Q[j]][j] = 'Q'
    for i in range(n):
        print("".join(board[i]))
    print()   

Queue = [state(n)]
solutions = []

while Queue:
    s = Queue.pop(0)
    if s.col == n:
        solutions.append(s.q_list[:])
    else:
        Queue.extend(successor(s))

for sol in solutions:
    printQueens(sol)
    
print(f"Total solutions: {len(solutions)}")
