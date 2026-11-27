"""
🧮 Problem 5: Merge Sort Performance

Topic: Divide & Conquer – Merge Sort

Sort the list of integers using merge sort.

Input

6
5 2 4 6 1 3


1 2 3 4 5 6

"""

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr)//2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(L, R):
    res = []
    i = j = 0
    while i < len(L) and j < len(R):
        if L[i] <= R[j]:
            res.append(L[i]); i += 1
        else:
            res.append(R[j]); j += 1
    res += L[i:] + R[j:]
    return res

n = int(input())
arr = list(map(int, input().split()))
print(*merge_sort(arr))
