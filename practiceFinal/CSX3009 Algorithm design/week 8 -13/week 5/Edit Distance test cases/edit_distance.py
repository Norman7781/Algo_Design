#name - Thant Si Thu Naing
#id - 6611720
#section - 541
import sys
sys.setrecursionlimit(100000)

def edit_distance_rbf(i, j):
    if i == length_a:
        return length_b - j
    
    if j == length_b:
        return length_a - i
    
    if A[i] == B[j]:
        return edit_distance_rbf(i + 1, j + 1)
    
    insert_cost = 1 + edit_distance_rbf(i, j + 1)
    delete_cost = 1 + edit_distance_rbf(i + 1, j)
    substitute_cost = 1 + edit_distance_rbf(i + 1, j + 1)
    
    return min(insert_cost, delete_cost, substitute_cost)


def edit_distance_memoization(i, j):
    if i == length_a:
        return length_b - j
    
    if j == length_b:
        return length_a - i
    
    if (i, j) in memo:
        return memo[(i, j)]
    
    if A[i] == B[j]:
        return edit_distance_memoization(i + 1, j + 1)
    
    insert_cost = 1 + edit_distance_memoization(i, j + 1)
    delete_cost = 1 + edit_distance_memoization(i + 1, j)
    substitute_cost = 1 + edit_distance_memoization(i + 1, j + 1)
    result = min(insert_cost, delete_cost, substitute_cost)

    memo[(i, j)] = result
    return result

A = input()
B = input()
length_a = len(A)
length_b = len(B)
print(edit_distance_rbf(0, 0))
memo = {}
print(edit_distance_memoization(0, 0))