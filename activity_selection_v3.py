# 6611201 
# Aung Kaung Myat 
# 543 
import sys
import time

sys.setrecursionlimit(10000)
n = int(input())
activity = []
output = []
for i in range(n):
    S, F = map(int, input().split())
    activity.append((S, F))

timer = time.process_time()
activity.sort(key=lambda x: x[1])

count = 1
last_finish_time = activity[0][1]
output.append(activity[0])
for i in range(1, n):
    if activity[i][0] > last_finish_time:
        count += 1
        last_finish_time = activity[i][1]
        output.append(activity[i])

print(count)
for i in range(len(output)):
    print(output[i][0], end=' ')
timer = time.process_time() - timer
print(f"\nTime: {timer:.6f}s")