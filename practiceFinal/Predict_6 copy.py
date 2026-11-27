"""
Problem 6: The Grand Staircase (Divide & Conquer - fast matrix power)
The palace has a staircase of N steps. A trainee knight climbs 1, 2 or 3 steps at a time.
Count the number of different ways to reach the top from the ground (step 0), modulo 1,000,000,007.

Input
A single integer N, 0 <= N <= 10^18.

Output
The number of ways modulo 1,000,000,007.

Input                    Output
4                        7
10                       274
0                        1
1000000000000000000      538436942

Hint: f(n) = f(n-1) + f(n-2) + f(n-3), f(0)=1, f(1)=1, f(2)=2.
      [f(n) f(n-1) f(n-2)]^T = M^(n-2) [f(2) f(1) f(0)]^T, computed in O(log N) by squaring.
"""
MOD = 1_000_000_007

def mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) % MOD for j in range(3)] for i in range(3)]

def power(M, p):                           # divide & conquer: M^p = (M^(p/2))^2 [* M]
    if p == 0:
        return [[1,0,0],[0,1,0],[0,0,1]]
    half = power(M, p // 2)
    r = mul(half, half)
    return mul(r, M) if p % 2 else r

n = int(input())
if n <= 2:
    print([1, 1, 2][n])
else:
    M = [[1,1,1],[1,0,0],[0,1,0]]
    P = power(M, n - 2)
    print((P[0][0]*2 + P[0][1]*1 + P[0][2]*1) % MOD)
