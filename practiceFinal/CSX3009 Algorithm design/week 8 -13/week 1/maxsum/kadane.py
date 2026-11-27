import time
def kadane(A):
    max_current = max_global = A[0]
    for i in range(1, len(A)-1):
        max_current = max(A[i], max_current + A[i])
        if max_current > max_global:
            max_global = max_current
    return max_global

# A = [1,2,3,4,5]
# print(kadane(A))

numbers = list(map(int, input().split()))

def kadane_algorithm(numbers):
    max_sum = 0
    current_sum = 0

    for num in range(0, len(numbers)):
        current_sum = max(numbers[num], current_sum + numbers[num])
        max_sum = max(max_sum, current_sum)

    return max(max_sum, 0)

start_time = time.process_time()
mx = kadane_algorithm(numbers)
end_time = time.process_time()
print(mx)
print("time ", end_time - start_time)
