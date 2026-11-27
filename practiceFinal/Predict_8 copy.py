"""
Problem 8: The Royal Scribe (Dynamic Programming - edit distance)
A scribe copies a royal decree but made mistakes. In one operation he can insert one letter,
delete one letter, or replace one letter with another. Find the minimum number of operations to
turn the scribe's word A into the correct word B.

Input
Line 1: the word A.   Line 2: the word B.
Each word has 1 to 1000 lowercase English letters.

Output
A single integer.

Input          Output
kitten
sitting        3

flaw
lawn           2

abc
abc            0
"""
A = input().strip()
B = input().strip()
n, m = len(A), len(B)
dp = [[0] * (m + 1) for _ in range(n + 1)]   # dp[i][j] = cost to turn A[:i] into B[:j]
for i in range(n + 1): dp[i][0] = i
for j in range(m + 1): dp[0][j] = j
for i in range(1, n + 1):
    for j in range(1, m + 1):
        if A[i-1] == B[j-1]:
            dp[i][j] = dp[i-1][j-1]
        else:
            dp[i][j] = 1 + min(dp[i-1][j-1], dp[i-1][j], dp[i][j-1])
print(dp[n][m])
