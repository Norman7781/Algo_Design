"""
Problem 1: Fiber Connection Network (MST, Kruskal)
Your problem is correct (output 19). Here is a harder variant that exams like to use:
Some lines are already built (cost 0). Find the minimum cost to connect all cities.

Input: n m, then m lines u v cost, then k, then k lines u v (already built)

5 6
0 1 4
0 2 3
1 2 2
1 3 5
2 3 6
3 4 7
1
3 4

Output: 10


"""

n, m = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(m)]
k = int(input())
parent = list(range(n))

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

for _ in range(k):                      # pre-built lines: union for free
    a, b = map(int, input().split())
    parent[find(a)] = find(b)

cost = 0
for u, v, w in sorted(edges, key=lambda e: e[2]):
    ru, rv = find(u), find(v)
    if ru != rv:
        parent[ru] = rv
        cost += w
print(cost)