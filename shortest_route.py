# Aung Kaung Myat 
# 6611201 
# 541 

from sys import stdin
import sys
sys.path.append('/Users/norman/Downloads')

INF = 10**9
V = int(input())
adj = [ [] for i in range(V) ]

for line in stdin:
    x = line.split()
    u = int(x[0])
    v = int(x[1])
    w = int(x[2])
    adj[u].append((v, w))
    adj[v].append((u, w))

from simplePriorityQueue import SimplePriorityQueue

class State:
    def __init__(self, u, d):
        self.u = u
        self.d = d

def successor(s):
    global shortest 

    succ = []
    for a in adj[s.u]:
        v = a[0]
        w = a[1]
        if s.d + w < shortest[v]:
            shortest[v] = s.d + w
            succ.append(State(v, s.d + w))
    return succ
shortest = [INF] * V

def cityCompare(x , y):
    return x.d < y.d

shortest[0] = 0
s = State(0, 0)
pq = SimplePriorityQueue(cityCompare)
pq.enqueue(s)
while not pq.empty():
    s = pq.dequeue()
    if s.d > shortest[s.u]:
        continue
    if s.u == V - 1:
        break
    for i in successor(s):
        pq.enqueue(i)

print(s.d)