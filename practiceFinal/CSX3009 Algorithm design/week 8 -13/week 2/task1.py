#name - Thant Si Thu Naing
# Id - 6611720
# section - 541

n = int(input("Enter a number: "))
x = [0] * n

def comb(i): 
    if i == n:
        print(*x)
        return 
    x[i] = 0
    comb(i+1)
    x[i] = 1
    comb(i+1)
    
comb(0)


