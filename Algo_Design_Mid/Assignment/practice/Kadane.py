max_ending_here = arr[0]
max_so_far = arr[0]
start = end = temp_start = 0

for i in range(1, n):
    if arr[i] > max_ending_here + arr[i]:
        max_ending_here = arr[i]
        temp_start = i
    else:
        max_ending_here += arr[i]

    if max_ending_here > max_so_far:
        max_so_far = max_ending_here
        start = temp_start
        end = i

print(max_so_far, start, end)