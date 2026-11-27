#name - Thant Si Thu Naing
#id - 6611720
#section - 541
import time
import sys
sys.setrecursionlimit(10000)

L = int(input())
FLAT = 0
UPPER2 = 1
LOWER2 = 2

def nWays(d, s):
    if (d == L):
        if s == FLAT:
            return 1
        else:
            return 0
    if (d > L):
        return 0
    else:
        counter = 0
        if (s == FLAT):   #FLAT to UPPER2 & LOWER2
            counter += nWays(d+1, UPPER2)
            counter += nWays(d+1, LOWER2)   
            counter += nWays(d+2, FLAT) #FLAT to FLAT
        else:  #s is either UPPER2 or LOWER2
            counter += nWays(d+1, FLAT) 
            counter += nWays(d+2, s)
        return counter
    
start_time = time.process_time()
print(nWays(0, FLAT))
end_time = time.process_time()
print(f"{end_time - start_time:.6f} seconds")

#larget input -> 24 is more than 1 second, approximately 1.3 second