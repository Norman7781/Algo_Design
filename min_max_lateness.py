# 6611201
# Aung Kaung Myat 
# 543 

n = int(input())
jobs = []

# sort jobs by deadline
for i in range(n):
    length, deadline = map(int, input().split())
    jobs.append((length, deadline, i))

jobs.sort(key=lambda x: x[1])  
current_time = 0
max_lateness = 0
order = []

for length, deadline, job_no in jobs:
    current_time += length
    lateness = current_time - deadline
    if lateness < 0:
        lateness = 0
    if lateness > max_lateness:
        max_lateness = lateness
    order.append(job_no)

print(*order)
print(max_lateness)

# Jobs from earlier deadlines are done first.
# Greedy strategy minimizes the maximum lateness