#Aung Kaung Myat 
# 6611201 
# 543

import time 

int_list = list(map(int, input().split()))
start_time = time.process_time()

current_sum = int_list[0]
max_sum = int_list[0]

for i in int_list[1:]:
    current_sum = max(i, current_sum + i)
    max_sum = max(max_sum, current_sum)

end_time = time.process_time()

print(max_sum)
print(f"Execution time: {end_time - start_time} seconds")