# ID:6611201
# Aung Kaung Myat 
# 543

n = int(input())
data = [int(input()) for _ in range(n)]

max_sum = 0
current = 0

for i in data:
    current += i
    if current > max_sum:
        max_sum = current
    if current < 0:
        current = 0

print(max_sum)