# 6611201 
# Aung Kaung Myat 
# 543 

a = int(input("Enter a: "))
x = int(input("Enter x: "))

def expo(a, x):
    # Base case
    if x == 0:
        return 1

    # Divide-and-conquer
    half = expo(a, x // 2)

    if x % 2 == 0:
        answer = half * half
    else:
        answer = a * half * half

    return answer % 2147483647

# Big-O: O(log x)
print(expo(a, x))