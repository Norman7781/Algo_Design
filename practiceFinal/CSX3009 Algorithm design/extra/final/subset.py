def subset_sum(numbers, target):
    n = len(numbers)
    dp = [[False] * (target + 1) for _ in range(n + 1)]
    
    # Base case
    dp[0][0] = True

    for i in range(1, n + 1):
        for j in range(target + 1):
            if numbers[i - 1] > j:
                dp[i][j] = dp[i - 1][j]
            else:
                dp[i][j] = dp[i - 1][j] or dp[i - 1][j - numbers[i - 1]]

    return dp[n][target]
