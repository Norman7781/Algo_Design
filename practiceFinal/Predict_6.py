"""
Problem 7: Counting Disorder (Divide and Conquer, merge sort)
An inversion is a pair i < j with A[i] > A[j]. Given N ≤ 100,000 integers, count the inversions in O(N log N).

Input	         Output
2 4 1 3 5	     3
5 4 3 2 1	     10


"""

def sort_count(a):
    if len(a) <= 1: return a, 0
    mid = len(a) // 2
    L, x = sort_count(a[:mid])
    R, y = sort_count(a[mid:])
    merged, cnt, i, j = [], x + y, 0, 0
    while i < len(L) and j < len(R):
        if L[i] <= R[j]:
            merged.append(L[i]); i += 1
        else:
            merged.append(R[j]); j += 1
            cnt += len(L) - i           # all remaining L elements are > R[j]
    merged += L[i:] + R[j:]
    return merged, cnt

a = list(map(int, input().split()))
print(sort_count(a)[1])