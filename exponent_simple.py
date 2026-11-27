# 6611201 
# Aung Kaung Myat 
# 543 

a = int(input("Enter a: "))
x = int(input("Enter x: "))

def expo(a, x):
    result = 1

    # Big-O: O(x)
    for i in range(x):
        result *= a

    return result % 2147483647

print(expo(a, x))