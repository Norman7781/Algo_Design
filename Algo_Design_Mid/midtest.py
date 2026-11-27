N = int(input())
X = list(map(int, input().split()))
D = list(map(int, input().split()))
 
current_point = 0
total_point = 0
start = 0
 
for i in range(N) :
    remaining_distance = X[i] - D[i]
 
    current_point += remaining_distance
    total_point += remaining_distance
 
    if current_point < 0 :
        start = i + 1
        current_point = 0
 
if total_point < 0 :
    print(-1)
else :
    print (start)
            
