import heapq

class Item:
    def __init__(self, value, weight):
        self.value = value
        self.weight = weight
        self.ratio = value / weight

class Node:
    def __init__(self, level, profit, weight, bound):
        self.level = level
        self.profit = profit
        self.weight = weight
        self.bound = bound

    def __lt__(self, other):
        # For max heap (reverse)
        return self.bound > other.bound


def bound(node, n, capacity, items):
    if node.weight >= capacity:
        return 0
    profit_bound = node.profit
    j = node.level + 1
    total_weight = node.weight

    # take items fractionally to compute upper bound
    while j < n and total_weight + items[j].weight <= capacity:
        total_weight += items[j].weight
        profit_bound += items[j].value
        j += 1

    if j < n:
        profit_bound += (capacity - total_weight) * items[j].ratio

    return profit_bound


def knapsack(items, capacity):
    n = len(items)
    items.sort(key=lambda x: x.ratio, reverse=True)

    Q = []
    max_profit = 0

    root = Node(-1, 0, 0, 0)
    root.bound = bound(root, n, capacity, items)
    heapq.heappush(Q, root)

    while Q:
        node = heapq.heappop(Q)

        if node.bound > max_profit and node.level < n - 1:
            next_level = node.level + 1

            # include
            include = Node(next_level,
                           node.profit + items[next_level].value,
                           node.weight + items[next_level].weight,
                           0)
            if include.weight <= capacity and include.profit > max_profit:
                max_profit = include.profit
            include.bound = bound(include, n, capacity, items)
            if include.bound > max_profit:
                heapq.heappush(Q, include)

            # exclude
            exclude = Node(next_level, node.profit, node.weight, 0)
            exclude.bound = bound(exclude, n, capacity, items)
            if exclude.bound > max_profit:
                heapq.heappush(Q, exclude)

    return max_profit


# -------------------------
# Simple Input Format
# -------------------------
if __name__ == "__main__":
    N, M = map(int, input().split())  # number of items and capacity
    w = list(map(int, input().split()))  # values
    v = list(map(int, input().split()))  # weights

    items = [Item(w[i], v[i]) for i in range(N)]
    print(knapsack(items, M))
