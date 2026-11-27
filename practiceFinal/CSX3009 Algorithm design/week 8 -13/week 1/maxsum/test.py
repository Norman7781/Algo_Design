from maxsum_v1 import max_sum_v1

# Test with increasing sizes to estimate
test_sizes = [10000, 25600, 100000]

for size in test_sizes:
    # Create test data
    test_sequence = list(range(-size//2, size//2))
    
    result, time_taken = max_sum_v1(test_sequence)
    print(f"n={size}: {time_taken:.2f} seconds")
    
    # Estimate time for n=10,000, 25,600, and 100,000 based on O(n³)
    if size in [1000, 2000, 3000, 5000]:  # Only estimate for smaller sizes
        estimated_10k = time_taken * (10000/size)**3
        estimated_25600 = time_taken * (25600/size)**3
        estimated_100k = time_taken * (100000/size)**3
        
        print(f"Estimated time for n=10,000: {estimated_10k/60:.1f} minutes")
        print(f"Estimated time for n=25,600: {estimated_25600/60:.1f} minutes")
        print(f"Estimated time for n=100,000: {estimated_100k/60:.1f} minutes")
        print()
# This code tests the max_sum_v1 function with increasing sizes of input sequences

