# name - Thant Si Thu Naing
# id - 6611720
# section - 541

N = int(input())
prices = list(map(int, input().split()))
dp = [0] * (N+3)

for i in range(N-1, -1, -1):
    p1 = prices[i] + dp[i+1]
    p2 = float('inf')
    p3 = float('inf')
    
    if i + 1 < N:
        cheap_one = min(prices[i], prices[i+1])
        p2 = (prices[i] + prices[i+1] - 0.5 * cheap_one) + dp[i+2]
        
    if i + 2 < N:
        cheapest = min(prices[i], prices[i+1], prices[i+2])
        p3 = (prices[i] + prices[i+1] + prices[i+2] - cheapest) + dp[i+3]
        
    dp[i] = min(p1,p2,p3)
    
result = dp[0]
print(f"{result:.1f}")
