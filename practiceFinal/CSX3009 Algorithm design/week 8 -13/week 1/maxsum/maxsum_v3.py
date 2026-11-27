#name - Thant Si Thu Naing
# Id - 6611720
# section - 541


import time

def max_sum_v3(sequence):
    n = len(sequence)
    if n == 0:
        return 0, 0
    
    start_time = time.process_time()
    
    current_sum = 0
    max_sum = 0
    
    for i, num in (sequence):
        current_sum = max(current_sum + num, 0)
        max_sum = max(max_sum, current_sum)

    end_time = time.process_time()
    return max_sum, end_time - start_time

def main():
    sequence = [-2,-3,4,-1,-2,1,5,-3]
    #sequence = input(" ").strip().split()
    #sequence = list(map(int, sequence))
    max_sum, elapsed_time = max_sum_v3(sequence)
    print(f"Maximum sum: {max_sum}")
    print(f"Elapsed time: {elapsed_time:.6f} seconds")

if __name__ == "__main__":
    main()