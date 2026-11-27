# ID : 6611919
# Name : Wyne Nadi 
# Sec. : 541

import sys 

sys.setrecursionlimit(10000)

str1 = input()
str2 = input()

len_str1 = len(str1)
len_str2 = len(str2)

dp = [[0] * (len_str2 + 1) for _ in range(len_str1 + 1)]

for i in range(len_str1 + 1) :
    dp[i][0] = i

for j in range(len_str2 + 1) :
    dp[0][j] = j

for i in range(1, len_str1 + 1):
    for j in range(1, len_str2 + 1) :

        if str1[i - 1] == str2[j -1] :
            dp[i][j] = dp[i-1][j-1]

        else:
            insert_op = dp[i][j - 1]
            delete_op = dp[i - 1][j]
            replace_op = dp[i - 1][j - 1]

            dp[i][j] = 1 + min(insert_op, delete_op, replace_op)

print("Edit Distance:", dp[len_str1][len_str2])