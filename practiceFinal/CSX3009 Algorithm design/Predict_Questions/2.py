"""
Problem 2: Robot Delivery Path

Topic: Uniform Cost Search (UCS)

5 6
0 1 2
0 2 4
1 2 1
1 3 7
2 4 3
3 4 2
0 4

6

Hint: Use Uniform Cost Search (Dijkstra).
"""

import heapq

def ucs(V, edges, start, goal):
    graph = {i: [] for i in range(V)}
    for u, v, w in edges:
        graph[u].append((v, w))
        graph[v].append((u, w))
    pq = [(0, start)]
    visited = {}
    while pq:
        cost, node = heapq.heappop(pq)
        if node == goal:
            return cost
        if node in visited and cost >= visited[node]:
            continue
        visited[node] = cost
        for nei, w in graph[node]:
            heapq.heappush(pq, (cost + w, nei))

V, E = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(E)]
start, goal = map(int, input().split())
print(ucs(V, edges, start, goal))
