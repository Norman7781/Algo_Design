import time
import sys
sys.setrecursionlimit(10000)

def fib_m(n, memo ={}):
    if n <= 1:
        return n
    if n not in memo:
        memo[n] = fib_m(n-1, memo) + fib_m(n-2, memo)
    return memo[n]

def fib(n):
    if n <= 1:
        return n
    else:
        return fib(n-1) + fib(n-2)
    
start_time = time.process_time()
fib(15)
end_time = time.process_time()
print(f"{end_time - start_time:.6f} seconds")

