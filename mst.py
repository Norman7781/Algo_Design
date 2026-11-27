# 6611201 
# Aung Kaung Myat
# 543 

class DisjointSets:
    def __init__(self, n):
        self.p = list(range(n))
        self.rank = [0] * n

    def findset(self, u):
        if self.p[u] == u:
            return u
        else:
            self.p[u] = self.findset(self.p[u])
            return self.p[u]

    def union(self, u, v):
        a = self.findset(u)
        b = self.findset(v)

        if self.rank[a] < self.rank[b]:
            self.p[a] = b
        else:
            self.p[b] = a

            if self.rank[a] == self.rank[b]:
                self.rank[a] += 1


V, E = map(int, input().split())
edges = []

for i in range(E):
    u, v, w = map(int, input().split())
    edges.append((w, u, v))

edges.sort()

djs = DisjointSets(V)

mst_weight = 0
edge_used = 0

for w, u, v in edges:
    if djs.findset(u) != djs.findset(v):
        djs.union(u, v)
        mst_weight += w
        edge_used += 1

        if edge_used == V - 1:
            break

print("Output:", mst_weight)

# Time Complexity: O(E log E) where E is the number of edges in the graph. The sorting of edges takes O(E log E) time, and the union-find operations take nearly constant time on average.