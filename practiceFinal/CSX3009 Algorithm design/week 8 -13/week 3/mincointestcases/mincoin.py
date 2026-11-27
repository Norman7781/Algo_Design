#name - Thant Si Thu Naing
#id - 6611720
#section - 541

import sys
sys.setrecursionlimit(10000)

coins = list(map(int, input("Enter coin : ").split()))
amount = int(input("Enter amount to change: "))
count = 0
minCoin = {}

#straight forward recursive
def mincoin(n, C):
    global count
    count += 1
    if n == 0:
        return 0
    
    v = float('inf')

    for c in C:
        if c <= n:
            v = min(mincoin(n-c, C)+1,v)
    return v

#Memorization
def mincoin_m(n, C):
    global count
    count += 1
    if n in minCoin:
        return minCoin[n]
    
    if n == 0:
        return 0
    
    v = float('inf')

    for c in C:
        if c <= n:
            v = min(mincoin_m(n-c,C)+ 1, v)
    minCoin[n] = v
    return v

print(mincoin_m(amount, coins))
print(count)
