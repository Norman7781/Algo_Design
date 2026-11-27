"""
🧭 Problem 1: Fiber Connection Network

Topic: Minimum Spanning Tree (Greedy – Kruskal’s Algorithm)

A telecommunication company must connect all branch offices with minimum cost.
Each possible connection has a cost.
Find the total minimum cost to connect all offices.

Input

4 5
0 1 10
0 2 6
0 3 5
1 3 15
2 3 4

19

Topic: Minimum Spanning Tree (Greedy – Kruskal’s Algorithm)
"""
def kruskal(V, edges):
    parent = list(range(V))
    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]
    def union(a, b):
        parent[find(a)] = find(b)

    edges.sort(key=lambda x: x[2])
    cost = 0
    for u, v, w in edges:
        if find(u) != find(v):
            union(u, v)
            cost += w
    return cost

n, m = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(m)]
print(kruskal(n, edges))

