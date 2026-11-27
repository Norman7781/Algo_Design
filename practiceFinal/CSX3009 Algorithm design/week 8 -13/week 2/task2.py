#name - Thant Si Thu Naing
# Id - 6611720
# section - 541

n = int(input("Enter n : "))
k = int(input("Enter k : ")) 
x = [0] * n

def comb(i, ones=0): 
    if i == n:
        if ones == k:
            print(*x)
            return 1
        return 0
    x[i] = 0
    count = comb(i + 1, ones)
    x[i] = 1
    count += comb(i + 1, ones + 1)
    return count

print("Valid combinations with exactly", k, "ones:")
total = comb(0)
print("Total combinations:", total)


