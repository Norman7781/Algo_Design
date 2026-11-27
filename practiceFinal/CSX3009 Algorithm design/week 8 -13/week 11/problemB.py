#name - Thant Si Thu Naing
#id - 6611720
#section - 541

# x = list(map(int, input().split()))
# n = len(x)

def max_crossing_sum(arr, left, mid, right):
    left_sum = float('-inf')
    temp_sum = 0
    for i in range(mid, left - 1, -1):
        temp_sum += arr[i]
        left_sum = max(left_sum, temp_sum)

    right_sum = float('-inf')
    temp_sum = 0
    for i in range(mid + 1, right + 1):
        temp_sum += arr[i]
        right_sum = max(right_sum, temp_sum)

    return left_sum + right_sum

def maxSubSum(x, left, right):
    if left == right:
        return x[left]

    middle = (left + right) // 2

    ma = maxSubSum(x, left, middle)              # best in left half
    mb = maxSubSum(x, middle + 1, right)         # best in right half
    mc = max_crossing_sum(x, left, middle, right) # best crossing

    return max(ma, mb, mc)

arr = [-2, -3, 4, -1, -2, 1, 5, -3]
n = len(arr)
result = maxSubSum(arr, 0, n-1)
print(result)