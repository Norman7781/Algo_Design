#name - Thant Si Thu Naing
#id - 6611720
#section - 541

import sys
sys.setrecursionlimit(10000)

N, M = map(int, input().split())
w = list(map(int, input().split()))
v = list(map(int, input().split()))
count = 0
memo = {} 

#brute force with two stage
def maxVal(i,C):
    global count
    count += 1
    if i == N:
        return 0
    else:
        skip = maxVal(i+1, C)
        if w[i] <= C:
            take = v[i] + maxVal(i+1, C-w[i])
        else:
            take = -1
        return max(skip, take)

print(maxVal(0, M))
print("count = ", count)


#memo
def maxVal_m(i, C):
    global count, memo
    count += 1

    if (i, C) in memo:
        return memo[(i, C)]

    if i == N:
        result = 0
    else:
        skip = maxVal(i + 1, C)
        if w[i] <= C:
            take = v[i] + maxVal(i + 1, C - w[i])
        else:
            take = -1
        result = max(skip, take)
    memo[(i, C)] = result  
    return result

