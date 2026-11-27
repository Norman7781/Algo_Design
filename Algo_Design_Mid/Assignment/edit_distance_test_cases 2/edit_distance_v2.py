# ID : 6611919
# Name : Wyne Nadi 
# Sec. : 541

import sys
import time 

sys.setrecursionlimit(10000)

starting_time = time.process_time()

str1 = input()
str2 = input()

storage = {} 

def edit_distance(str1, str2, i, j) :
    len_str1 = len(str1)
    len_str2 = len(str2)

    if i == len_str1:
        return len_str2 - j

    if j == len_str2:
        return len_str1 - i

    if (i, j) in storage:
        return storage[(i, j)]

    if str1[i] == str2[j]:
        result = edit_distance(str1, str2, i + 1, j + 1)
    else:
        insert_op = 1 + edit_distance(str1, str2, i, j + 1)
        delete_op = 1 + edit_distance(str1, str2, i + 1, j)
        replace_op = 1 + edit_distance(str1, str2, i + 1, j + 1)

        result = min(insert_op, delete_op, replace_op)

    storage[(i, j)] = result
    return result

result = edit_distance(str1, str2, 0, 0)

print("Edit Distance:", result)

end_time = time.process_time()
print("Duration: ", end_time - starting_time)
