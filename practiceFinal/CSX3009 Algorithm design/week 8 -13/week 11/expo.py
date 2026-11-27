#name - Thant Si Thu Naing
#id - 6611720
#section - 541

import time

a = 2 # base
x = 212 # exponent
mod = 2147483647

def expo(a, x):
    result = 1 
    for _ in range(x):
        result = (result * a) % mod # in each iter, * result
    return result

start_time = time.time()
print("Result:", expo(a, x))  
print("Expected:", pow(a, x, mod))
end_time = time.time()

print(f"Running time -> {end_time - start_time:.6f}") 