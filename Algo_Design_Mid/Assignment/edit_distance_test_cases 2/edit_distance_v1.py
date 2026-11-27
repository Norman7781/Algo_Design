# ID : 6611919
# Name : Wyne Nadi 
# Sec. : 541 

import sys 
import time 

sys.setrecursionlimit(10000)

starting_time = time.process_time()

str1 = input()
str2 = input()

def edit_distance(str1, str2, i, j):
    len_str1 = len(str1)
    len_str2 = len(str2)

    if i == len_str1 : 
        return len_str2 - j
    
    if j == len_str2: 
        return len_str1 - i 
    
    if str1[i] == str2[j] :
        return edit_distance(str1, str2, i+1, j+1)
    
    else : 
        insert_op = 1 + edit_distance(str1, str2, i, j+1)
        delete_op = 1 + edit_distance(str1, str2, i+1, j)
        replece_op = 1 + edit_distance(str1, str2, i+1, j+1)

    return min(insert_op, delete_op, replece_op)

result = edit_distance(str1, str2, 0, 0)
print("Edit Distance: ", result)
end_time = time.process_time()
print("Duration: ", end_time - starting_time)