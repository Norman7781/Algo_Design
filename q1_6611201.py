# 6611201
# AUng Kaung Myat
# 543

# 1201= 1+2+0+1=4

import sys
K = 5
D = 4
def solve(a):
    if len(a) <= 1:
        return a, 0
    mid = len(a) // 2
    L, cl = solve(a[:mid])
    R, cr = solve(a[mid:])
    cnt = cl + cr
    j = 0
    for x in L:                     
        while j < len(R) and R[j] < x - K:
            j += 1
        cnt += j
    return sorted(L + R), cnt

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    a = list(map(int, data[1:1 + n]))
    print(solve(a)[1])

main() 
