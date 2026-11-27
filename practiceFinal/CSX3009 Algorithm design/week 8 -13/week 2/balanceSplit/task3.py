#name - Thant Si Thu Naing
# Id - 6611720
# section - 541

values = list(map(int, input(" ").split()))
n = len(values)
min_diff = float('inf')

def balance_split(i, group1_sum, group2_sum):
    global min_diff
    if i == n:
        diff = abs(group1_sum - group2_sum)
        min_diff = min(min_diff, diff)
        return
    balance_split(i + 1, group1_sum + values[i], group2_sum)
    balance_split(i + 1, group1_sum, group2_sum + values[i])

balance_split(0, 0, 0)
print("Minimal possible difference between two groups:", min_diff)
