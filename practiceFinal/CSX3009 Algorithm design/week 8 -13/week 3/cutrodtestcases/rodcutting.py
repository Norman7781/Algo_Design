#name - Thant Si Thu Naing
#id - 6611720
#section - 541

import sys
sys.setrecursionlimit(100000)

prices = list(map(int, input("Enter prices : ").split()))
length = len(prices)  
max_revenue = {}  
count = 0        

def maxRev_m(n):
    global count
    count += 1
    
    if n in max_revenue:
        return max_revenue[n]
    
    #base case
    if n == 0:
        return 0

    v = float('-inf')
    for i in range(1, n + 1):
        if i <= length:
            v = max(prices[i - 1] + maxRev_m(n - i), v)

    max_revenue[n] = v
    return v

result = maxRev_m(length)
print("Maximum revenue:", result)
print(count)


