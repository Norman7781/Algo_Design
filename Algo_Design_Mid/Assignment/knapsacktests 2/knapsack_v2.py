# ID : 6611919
# Name : Wyne Nadi
# Sec. : 541 

import time 

import sys 
sys.setrecursionlimit(10000)

starting_time = time.process_time() 

N,M = map(int, input().split())
w = list(map(int, input().split()))
v = list(map(int, input().split()))

recurssion_count = 0 

def maxValue(i,C) : # index i, capacity C 
    global recurssion_count 
    recurssion_count += 1 
    if i == N :
        return 0
    else :
        skip = maxValue(i+1, C)
        if w[i] <= C : # w[i] does not exceed capacity 
            take = v[i] + maxValue(i+1, C-w[i])
        else :
            take = -1 
        return max(skip, take)
    
print(maxValue(0,M))
print("Recurssion Count: ", recurssion_count)
ending_time = time.process_time()
print("Duration : ", ending_time - starting_time)

