# name - Thant Si Thu Naing
# id - 6611720
# section - 541

L = int(input())
FLAT = 0
UPPER2 = 1
LOWER2 = 2

memo = [[None for _ in range(3)] for _ in range(L+1)]

def nWays(d, s):
    if memo [d][s] != None:
      return memo[d][s]
    if d == L:
        if s == FLAT:
            return 1
        else:
            return 0
    else:
        counter = 0
        if s == FLAT:
            counter += nWays(d+1, UPPER2)
            counter += nWays(d+1, LOWER2)   
            if d < L-1:
                counter += nWays(d+2, FLAT)
        else:  
            counter += nWays(d+1,FLAT)
            if d < L-1:
                counter += nWays(d+2, s)
        memo [d][s] = counter
        return counter
max1 = -1
for l in range(L,-1,-1):
    for i in range(3):
        max1 = max(nWays(l,i),max1)

print(nWays(0, FLAT))


