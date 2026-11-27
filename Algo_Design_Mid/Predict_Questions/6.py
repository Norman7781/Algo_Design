"""
🧮 Problem 6: Fibonacci Matrix Power

Topic: Divide & Conquer + Matrix Exponentiation

Compute F(n) using fast matrix exponentiation.

Input
10

55

"""

def mat_mult(A, B):
    return [
        [A[0][0]*B[0][0]+A[0][1]*B[1][0],
         A[0][0]*B[0][1]+A[0][1]*B[1][1]],
        [A[1][0]*B[0][0]+A[1][1]*B[1][0],
         A[1][0]*B[0][1]+A[1][1]*B[1][1]]
    ]

def mat_pow(M, n):
    if n == 1: return M
    half = mat_pow(M, n//2)
    res = mat_mult(half, half)
    if n % 2:
        res = mat_mult(res, M)
    return res

def fib(n):
    if n <= 1: return n
    F = mat_pow([[1,1],[1,0]], n-1)
    return F[0][0]

print(fib(int(input())))
