N,K,S = list(map(int,input().split()))
position = [S]
score = [0]
for i in range(N):
   p,s = list(map(int,input().split()))
   position.append(p)
   score.append(s)

dp = [0 for _ in range(N+1)]
for i in range(1,N+1):
    for j in range(i-1, -1, -1):
        if j == 0 or dp[j] != 0:
            if abs(position[i] - position[j]) <= K:
                dp [i] = max(dp[i], score[i] + dp[j])

print(max(dp))
