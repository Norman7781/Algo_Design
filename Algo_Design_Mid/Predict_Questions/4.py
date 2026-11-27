"""
Treasure Selection

Topic: Fractional Knapsack (Greedy)

A pirate can carry up to W kg.
Each treasure has value and weight.
Find the maximum value he can carry (fractions allowed).

Input

3 50
60 10
100 20
120 30

240.0

"""

def fractional_knapsack(items, W):
    items.sort(key=lambda x: x[0]/x[1], reverse=True)
    value = 0
    for v, w in items:
        if W >= w:
            W -= w
            value += v
        else:
            value += v * (W / w)
            break
    return value

n, W = map(int, input().split())
items = [tuple(map(int, input().split())) for _ in range(n)]
print(fractional_knapsack(items, W))
