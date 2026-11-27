#name - Thant Si Thu Naing
#id - 6611720
#section - 541

import sys
sys.setrecursionlimit(100000)

N, M = map(int, input().split())
w = list(map(int, input().split()))
v = list(map(int, input().split()))
count = 0
memo = {} 

def maxVal_m(i, C):
    global count, memo
    count += 1

    if (i, C) in memo:
        return memo[(i, C)]

    if i == N:
        result = 0
    else:
        skip = maxVal_m(i + 1, C)
        if w[i] <= C:
            take = v[i] + maxVal_m(i + 1, C - w[i])
        else:
            take = -1
        result = max(skip, take)
    memo[(i, C)] = result  
    return result

print(maxVal_m(0,M))
print("count = " , count)