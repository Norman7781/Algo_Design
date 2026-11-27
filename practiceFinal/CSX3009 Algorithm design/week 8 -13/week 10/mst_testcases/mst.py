#name - Thant Si Thu Naing
#id - 6611720
#section - 541

from disjointsets3 import DisjointSets

def kruskal_mst(V, edges):
    edges.sort(key=lambda x : x[2]) #sort by weight

    ds = DisjointSets(V)
    mst_weight = 0
    edge_count = 0

    #Process each edge
    for u,v, w in edges:
        if ds.findset(u) != ds.findset(v): #take the edge only if it connects different sets
            ds.union(u, v)
            mst_weight += w
            edge_count += 1
            if edge_count == V -1:
                break

    return mst_weight

V, E = map(int, input().split())
edges = []
for _ in range(E):
    u, v, w = map(int, input().split())
    edges.append((u, v, w))

result = kruskal_mst(V, edges)
print(result)

