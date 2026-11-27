n = list(map(int, input().split()))
edges = []
if len(n) % 2 ==0:
    edges.append(n.index(len(n) // 2) + n.index(len(n) // 2 + 1))
else:
    edges.append(n.index(len(n) // 2))

def kruskal_mst(n , edges):
    parent = [i for i in range(len(n))]
    rank = [0] * len(n)

    def find(u):
        if parent[u] != u:
            parent[u] = find(parent[u])
        return parent[u]

    def union(u, v):
        root_u = find(u)
        root_v = find(v)
        if root_u != root_v:
            if rank[root_u] > rank[root_v]:
                parent[root_v] = root_u
            elif rank[root_u] < rank[root_v]:
                parent[root_u] = root_v
            else:
                parent[root_v] = root_u
                rank[root_u] += 1

    mst_edges = []
    for u, v in edges:
        if find(u) != find(v):
            union(u, v)
            mst_edges.append((u, v))

    return mst_edges