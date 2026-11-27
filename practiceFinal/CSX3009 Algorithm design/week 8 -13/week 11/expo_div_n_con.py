#name - Thant Si Thu Naing
#id - 6611720
#section - 541
import time

a = 2 # base
x = 212 # exponent
mod = 2147483647

def expo(a, x):
    if x == 0:
        return 1
    else:
        SqrtA = expo(a, x // 2)
        if x % 2 == 0:
            return (SqrtA * SqrtA) % mod
        else:
            return ((SqrtA * SqrtA) * a) % mod
        
start_time = time.time()
print("Result:", expo(a, x))  
print("Expected:", pow(a, x, mod))
end_time = time.time()

print(f"Running time -> {end_time - start_time:.6f}") 