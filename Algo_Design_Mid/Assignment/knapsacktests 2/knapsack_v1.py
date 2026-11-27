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

x = [0]*N 

recurssion_count = 0 

def comb(i): # considering item i 
    global recurssion_count 
    recurssion_count += 1 
    if i == N :
        sumWeight = sumValue = 0 
        for j in range(N) :
            if x[j] == 1 : 
                sumWeight += w[j]
                sumValue += v[j]
            
            if sumWeight > M :
                return -1 
            
            else : 
                return sumValue 
    
    else : 
        x[i] = 0
        a = comb(i+1)
        x[i] = 1
        b = comb(i+1)
        return max(a,b)

print(comb(0))
print("Recurssion Count: ", recurssion_count)
ending_time = time.process_time()
print("Duration : ", ending_time - starting_time) 