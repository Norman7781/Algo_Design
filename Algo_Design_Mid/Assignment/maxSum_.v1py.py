# Aung Kaung Myat 
# 6611201
# 543

import time

int_list = list(map(int, input().split()))

start = time.process_time()

def Sum(i, j, k):
    s = 0
    for l in range(j, k+1):
        s += i[l]
    return s

max_sum = int_list[0]
for i in range(len(int_list)):
    for j in range(len(int_list)):
        sum = Sum(int_list, i, j)
        if sum >= max_sum:
            max_sum = sum


finish = time.process_time()
print(max_sum)
print("running time =", finish - start)