"""
Problem 6: Huge Pell Sequence (Divide and Conquer, matrix power)
Pell numbers: P(0)=0, P(1)=1, P(n)=2·P(n-1)+P(n-2). Given 0 ≤ n ≤ 10¹⁸, print P(n) mod 1,000,000,007.
Hint: [P(n), P(n-1)] = [[2,1],[1,0]]^(n-1) · [P(1), P(0)]

Input	Output
1	    1
10	    2378

"""
MOD = 10**9 + 7

def mul(A, B):
    return [[(A[0][0]*B[0][0] + A[0][1]*B[1][0]) % MOD, (A[0][0]*B[0][1] + A[0][1]*B[1][1]) % MOD],
            [(A[1][0]*B[0][0] + A[1][1]*B[1][0]) % MOD, (A[1][0]*B[0][1] + A[1][1]*B[1][1]) % MOD]]

def power(M, k):                        # divide and conquer: M^k = (M^(k/2))^2 [* M]
    if k == 0: return [[1, 0], [0, 1]]
    half = power(M, k // 2)
    sq = mul(half, half)
    return mul(sq, M) if k % 2 else sq

n = int(input())
print(0 if n == 0 else power([[2, 1], [1, 0]], n - 1)[0][0])