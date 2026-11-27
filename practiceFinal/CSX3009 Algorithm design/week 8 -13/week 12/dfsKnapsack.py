# name - Thant Si Thu Naing
# id - 6611720
# section - 541

import time

class obj:
    def __init__(self,w,v):
        self.w = w #weight
        self.v = v #value
        self.r = v/w #value to weight ratio

x = input().split()
N = int(x[0]) # Numbers of item
M = int(x[1]) # Knapsack capacity
w = input().split() #list of N weights
v = input().split() #list of M weights
item = []
for i in range(N):
    item.append(obj(int(w[i]),int(v[i])))

maxV = 0 #global best value
count = 0

def dfs(i, sumW, sumV): #item index i, total_weight, total_value
    global maxV, item, N, M, count

    count += 1
    
    if i == N: # at a leaf, base case
        if sumW <= M: #if the final weight fits, update the best value.
            maxV = max(maxV, sumV)
    else: # still have item left
        dfs(i+1, sumW, sumV) # skip item i
        dfs(i+1, sumW+item[i].w, sumV+item[i].v) # take item i

start_time = time.time()
dfs(0,0,0)
end_time = time.time()
print(maxV)
print(f"Running time -> {end_time - start_time:.6f}") 
print("Recursive count ", count)




    
