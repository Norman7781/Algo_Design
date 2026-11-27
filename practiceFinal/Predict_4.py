"""
Problem 5: Sliding Tiles (IDDFS and IDA*)
A 2x3 board holds tiles 1-5 and one blank (0). A move slides the blank up/down/left/right. The goal is 1 2 3 / 4 5 0. Find the minimum number of moves. (Input is guaranteed solvable.)

Input	           Output
1 2 3 / 0 4 5	    2
1 2 3 / 4 0 5	    1
1 2 3 / 4 5 0	    0


"""

goal = (1, 2, 3, 4, 5, 0)
start = tuple(map(int, input().split())) + tuple(map(int, input().split()))

def neighbors(s):
    p = s.index(0); r, c = divmod(p, 3)
    for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
        nr, nc = r+dr, c+dc
        if 0 <= nr < 2 and 0 <= nc < 3:
            q = nr*3 + nc
            l = list(s); l[p], l[q] = l[q], l[p]
            yield tuple(l)

def dls(s, limit, path):                # depth-limited DFS
    if s == goal: return True
    if limit == 0: return False
    for nb in neighbors(s):
        if nb not in path:
            path.add(nb)
            if dls(nb, limit-1, path): return True
            path.remove(nb)
    return False

depth = 0
while not dls(start, depth, {start}):   # increase the limit each round
    depth += 1
print(depth)