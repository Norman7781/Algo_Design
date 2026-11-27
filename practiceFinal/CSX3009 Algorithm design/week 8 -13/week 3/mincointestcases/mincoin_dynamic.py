#name - Thant Si Thu Naing
#id - 6611720
#section - 541

coins = list(map(int, input(" ").split()))
amount = int(input(" "))

def min_coins_dp(amount, coins):
    dp = [amount + 1] * (amount + 1)
    dp[0] = 0
    
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], dp[i-coin] + 1)
    
    if dp[amount] > amount:
        return -1
    else:
        return dp[amount]

result = min_coins_dp(amount, coins)
if result == -1:
    print("Cannot make exact change with given coins")
else:
    print(f"Minimum coins needed: {result}")
