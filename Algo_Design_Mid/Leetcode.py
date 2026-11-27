"""
================================================================================
ALGORITHM DESIGN - LEETCODE PRACTICE COLLECTION
================================================================================
Based on the structure of algorithms_example.py and the course topics shown.
Total: 8 algorithm sections, 10 LeetCode problems per section (80 problems).

Each problem includes:
- LeetCode number and difficulty
- Short problem description
- Why the technique fits
- Time and space complexity
- Python solution

IMPORTANT COURSE MAPPING:
- Maximum Subarray Sum: Brute Force, Accumulation, and Kadane's Algorithm
- Factorial/Fibonacci style: Recursion
- Balance Split: Recursive Exhaustive Search
- Minimum Coin Change: Greedy comparison, Recursion, Memoization, and DP
- 0-1 Knapsack: Recursive Brute Force, Memoization, and DP
- Edit Distance: Recursion, Memoization, and DP
- Fibonacci: Naive Recursion, Memoization, and DP

TABLE OF CONTENTS (exact starting lines):
Section 1: BRUTE FORCE                                   starts at line 37
Section 2: ACCUMULATION / PREFIX SUM                     starts at line 330
Section 3: RECURSION / EXHAUSTIVE SEARCH                 starts at line 638
Section 4: GREEDY ALGORITHMS                             starts at line 958
Section 5: DIVIDE AND CONQUER                            starts at line 1280
Section 6: MEMOIZATION (TOP-DOWN DP)                     starts at line 1608
Section 7: DYNAMIC PROGRAMMING (BOTTOM-UP)               starts at line 1933
Section 8: KADANE'S ALGORITHM                            starts at line 2231
================================================================================
"""

# ============================================================================
# SECTION 1: BRUTE FORCE
# ============================================================================
"""
Try every possible candidate directly. Best for learning, checking correctness, and small inputs.
"""

# ----------------------------------------------------------------------------
# PROBLEM 1.1: Two Sum (Brute Force)
# LeetCode 1 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Check every pair and return the two indices whose values add to target.

Example:
Input: nums = [2,7,11,15], target = 9
Output: [0,1]
Explanation: nums[0] + nums[1] = 2 + 7 = 9.

WHY BRUTE FORCE:
- This implementation demonstrates brute force.
- This version is included to practice and recognize the brute force pattern.

COMPLEXITY:
- Time O(n^2), Space O(1)
"""

def two_sum_bruteforce(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []

# ----------------------------------------------------------------------------
# PROBLEM 1.2: Maximum Subarray (Brute Force)
# LeetCode 53 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Try every starting point and extend the subarray while accumulating its sum.

Example:
Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6
Explanation: [4,-1,2,1] has the largest sum, which is 6.

WHY BRUTE FORCE:
- This implementation demonstrates brute force.
- This version is included to practice and recognize the brute force pattern.

COMPLEXITY:
- Time O(n^2), Space O(1)
"""

def max_subarray_bruteforce(nums):
    best = nums[0]
    for i in range(len(nums)):
        total = 0
        for j in range(i, len(nums)):
            total += nums[j]
            best = max(best, total)
    return best

# ----------------------------------------------------------------------------
# PROBLEM 1.3: Best Time to Buy and Sell Stock (Brute Force)
# LeetCode 121 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Try every buy day with every later sell day.

Example:
Input: prices = [7,1,5,3,6,4]
Output: 5
Explanation: Buy at 1 and sell at 6 for a profit of 5.

WHY BRUTE FORCE:
- This implementation demonstrates brute force.
- This version is included to practice and recognize the brute force pattern.

COMPLEXITY:
- Time O(n^2), Space O(1)
"""

def max_profit_bruteforce(prices):
    best = 0
    for buy in range(len(prices)):
        for sell in range(buy + 1, len(prices)):
            best = max(best, prices[sell] - prices[buy])
    return best

# ----------------------------------------------------------------------------
# PROBLEM 1.4: Contains Duplicate (Brute Force)
# LeetCode 217 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Compare every pair to see whether two values are equal.

Example:
Input: nums = [1,2,3,1]
Output: True
Explanation: The value 1 appears more than once.

WHY BRUTE FORCE:
- This implementation demonstrates brute force.
- This version is included to practice and recognize the brute force pattern.

COMPLEXITY:
- Time O(n^2), Space O(1)
"""

def contains_duplicate_bruteforce(nums):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] == nums[j]:
                return True
    return False

# ----------------------------------------------------------------------------
# PROBLEM 1.5: Valid Anagram (Brute Force)
# LeetCode 242 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
For each character, find and remove a matching character from the other string.

Example:
Input: s = 'anagram', t = 'nagaram'
Output: True
Explanation: Both strings contain the same characters with the same counts.

WHY BRUTE FORCE:
- This implementation demonstrates brute force.
- This version is included to practice and recognize the brute force pattern.

COMPLEXITY:
- Time O(n^2), Space O(n)
"""

def is_anagram_bruteforce(s, t):
    remaining = list(t)
    for ch in s:
        if ch not in remaining:
            return False
        remaining.remove(ch)
    return not remaining

# ----------------------------------------------------------------------------
# PROBLEM 1.6: Move Zeroes (Simple Repeated Scan)
# LeetCode 283 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Repeatedly move each zero to the right by adjacent swaps.

Example:
Input: nums = [0,1,0,3,12]
Output: [1,3,12,0,0]
Explanation: All zeroes are moved to the end while keeping the other values in order.

WHY BRUTE FORCE:
- This implementation demonstrates brute force.
- This version is included to practice and recognize the brute force pattern.

COMPLEXITY:
- Time O(n^2), Space O(1)
"""

def move_zeroes_bruteforce(nums):
    for _ in range(len(nums)):
        for i in range(len(nums) - 1):
            if nums[i] == 0:
                nums[i], nums[i + 1] = nums[i + 1], nums[i]
    return nums

# ----------------------------------------------------------------------------
# PROBLEM 1.7: Intersection of Two Arrays
# LeetCode 349 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
For every unique value in the first array, check whether it appears in the second.

Example:
Input: nums1 = [1,2,2,1], nums2 = [2,2]
Output: [2]
Explanation: The only distinct value appearing in both arrays is 2.

WHY BRUTE FORCE:
- This implementation demonstrates brute force.
- This version is included to practice and recognize the brute force pattern.

COMPLEXITY:
- Time O(n*m), Space O(k)
"""

def intersection_bruteforce(nums1, nums2):
    answer = []
    for value in nums1:
        if value in nums2 and value not in answer:
            answer.append(value)
    return answer

# ----------------------------------------------------------------------------
# PROBLEM 1.8: Maximum Product of Two Elements
# LeetCode 1464 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Try every pair and maximize (a-1)(b-1).

Example:
Input: nums = [3,4,5,2]
Output: 12
Explanation: Choose 4 and 5, so (4-1) * (5-1) = 12.

WHY BRUTE FORCE:
- This implementation demonstrates brute force.
- This version is included to practice and recognize the brute force pattern.

COMPLEXITY:
- Time O(n^2), Space O(1)
"""

def max_product_two_bruteforce(nums):
    best = 0
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            best = max(best, (nums[i] - 1) * (nums[j] - 1))
    return best

# ----------------------------------------------------------------------------
# PROBLEM 1.9: Count Good Pairs
# LeetCode 1512 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Count pairs i < j where nums[i] equals nums[j].

Example:
Input: nums = [1,2,3,1,1,3]
Output: 4
Explanation: There are four index pairs containing equal values.

WHY BRUTE FORCE:
- This implementation demonstrates brute force.
- This version is included to practice and recognize the brute force pattern.

COMPLEXITY:
- Time O(n^2), Space O(1)
"""

def num_identical_pairs_bruteforce(nums):
    count = 0
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] == nums[j]:
                count += 1
    return count

# ----------------------------------------------------------------------------
# PROBLEM 1.10: Richest Customer Wealth
# LeetCode 1672 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Calculate every customer's total and keep the largest.

Example:
Input: accounts = [[1,2,3],[3,2,1]]
Output: 6
Explanation: Each customer has total wealth 6.

WHY BRUTE FORCE:
- This implementation demonstrates brute force.
- This version is included to practice and recognize the brute force pattern.

COMPLEXITY:
- Time O(rows*cols), Space O(1)
"""

def maximum_wealth(accounts):
    best = 0
    for customer in accounts:
        total = 0
        for money in customer:
            total += money
        best = max(best, total)
    return best

# ============================================================================
# SECTION 2: ACCUMULATION / PREFIX SUM
# ============================================================================
"""
Build running totals so repeated range calculations become fast.
"""

# ----------------------------------------------------------------------------
# PROBLEM 2.1: Running Sum of 1d Array
# LeetCode 1480 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Store the cumulative total at each index.

Example:
Input: nums = [1,2,3,4]
Output: [1,3,6,10]
Explanation: Each position stores the sum from index 0 to that position.

WHY ACCUMULATION / PREFIX SUM:
- This implementation demonstrates accumulation / prefix sum.
- This version is included to practice and recognize the accumulation / prefix sum pattern.

COMPLEXITY:
- Time O(n), Space O(n)
"""

def running_sum(nums):
    answer = []
    total = 0
    for value in nums:
        total += value
        answer.append(total)
    return answer

# ----------------------------------------------------------------------------
# PROBLEM 2.2: Find Pivot Index
# LeetCode 724 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Use total sum and a running left sum to test each pivot.

Example:
Input: nums = [1,7,3,6,5,6]
Output: 3
Explanation: The sum to the left and right of index 3 is 11.

WHY ACCUMULATION / PREFIX SUM:
- This implementation demonstrates accumulation / prefix sum.
- This version is included to practice and recognize the accumulation / prefix sum pattern.

COMPLEXITY:
- Time O(n), Space O(1)
"""

def pivot_index(nums):
    total = sum(nums)
    left = 0
    for i, value in enumerate(nums):
        if left == total - left - value:
            return i
        left += value
    return -1

# ----------------------------------------------------------------------------
# PROBLEM 2.3: Range Sum Query - Immutable
# LeetCode 303 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Precompute prefix sums so each range sum uses subtraction.

Example:
Input: nums = [-2,0,3,-5,2,-1], query = sumRange(0,2)
Output: 1
Explanation: -2 + 0 + 3 = 1.

WHY ACCUMULATION / PREFIX SUM:
- This implementation demonstrates accumulation / prefix sum.
- This version is included to practice and recognize the accumulation / prefix sum pattern.

COMPLEXITY:
- Build O(n), Query O(1), Space O(n)
"""

class NumArray:
    def __init__(self, nums):
        self.prefix = [0]
        for value in nums:
            self.prefix.append(self.prefix[-1] + value)

    def sumRange(self, left, right):
        return self.prefix[right + 1] - self.prefix[left]

# ----------------------------------------------------------------------------
# PROBLEM 2.4: Subarray Sum Equals K
# LeetCode 560 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Count earlier prefix sums equal to current_sum - k.

Example:
Input: nums = [1,1,1], k = 2
Output: 2
Explanation: Two contiguous subarrays have a sum equal to 2.

WHY ACCUMULATION / PREFIX SUM:
- This implementation demonstrates accumulation / prefix sum.
- This version is included to practice and recognize the accumulation / prefix sum pattern.

COMPLEXITY:
- Time O(n), Space O(n)
"""

def subarray_sum(nums, k):
    counts = {0: 1}
    total = answer = 0
    for value in nums:
        total += value
        answer += counts.get(total - k, 0)
        counts[total] = counts.get(total, 0) + 1
    return answer

# ----------------------------------------------------------------------------
# PROBLEM 2.5: Product of Array Except Self
# LeetCode 238 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Accumulate products from the left, then multiply by products from the right.

Example:
Input: nums = [1,2,3,4]
Output: [24,12,8,6]
Explanation: Each output value is the product of every element except itself.

WHY ACCUMULATION / PREFIX SUM:
- This implementation demonstrates accumulation / prefix sum.
- This version is included to practice and recognize the accumulation / prefix sum pattern.

COMPLEXITY:
- Time O(n), Space O(1) extra
"""

def product_except_self(nums):
    answer = [1] * len(nums)
    left = 1
    for i in range(len(nums)):
        answer[i] = left
        left *= nums[i]
    right = 1
    for i in range(len(nums) - 1, -1, -1):
        answer[i] *= right
        right *= nums[i]
    return answer

# ----------------------------------------------------------------------------
# PROBLEM 2.6: Minimum Value to Get Positive Step by Step Sum
# LeetCode 1413 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Track the lowest running sum; the start value must offset it.

Example:
Input: nums = [-3,2,-3,4,2]
Output: 5
Explanation: Starting with 5 keeps every running total at least 1.

WHY ACCUMULATION / PREFIX SUM:
- This implementation demonstrates accumulation / prefix sum.
- This version is included to practice and recognize the accumulation / prefix sum pattern.

COMPLEXITY:
- Time O(n), Space O(1)
"""

def min_start_value(nums):
    total = minimum = 0
    for value in nums:
        total += value
        minimum = min(minimum, total)
    return 1 - minimum

# ----------------------------------------------------------------------------
# PROBLEM 2.7: Number of Ways to Split Array
# LeetCode 2270 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Use total and left accumulated sums to test every legal split.

Example:
Input: nums = [10,4,-8,7]
Output: 2
Explanation: Two split positions have left sum greater than or equal to right sum.

WHY ACCUMULATION / PREFIX SUM:
- This implementation demonstrates accumulation / prefix sum.
- This version is included to practice and recognize the accumulation / prefix sum pattern.

COMPLEXITY:
- Time O(n), Space O(1)
"""

def ways_to_split_array(nums):
    total = sum(nums)
    left = answer = 0
    for i in range(len(nums) - 1):
        left += nums[i]
        if left >= total - left:
            answer += 1
    return answer

# ----------------------------------------------------------------------------
# PROBLEM 2.8: Find the Highest Altitude
# LeetCode 1732 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Accumulate altitude changes and keep the maximum reached.

Example:
Input: gain = [-5,1,5,0,-7]
Output: 1
Explanation: The highest altitude reached is 1.

WHY ACCUMULATION / PREFIX SUM:
- This implementation demonstrates accumulation / prefix sum.
- This version is included to practice and recognize the accumulation / prefix sum pattern.

COMPLEXITY:
- Time O(n), Space O(1)
"""

def largest_altitude(gain):
    altitude = best = 0
    for change in gain:
        altitude += change
        best = max(best, altitude)
    return best

# ----------------------------------------------------------------------------
# PROBLEM 2.9: Left and Right Sum Differences
# LeetCode 2574 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Use a running left sum and the total right sum.

Example:
Input: nums = [10,4,8,3]
Output: [15,1,11,22]
Explanation: Each value is the absolute difference between its left and right sums.

WHY ACCUMULATION / PREFIX SUM:
- This implementation demonstrates accumulation / prefix sum.
- This version is included to practice and recognize the accumulation / prefix sum pattern.

COMPLEXITY:
- Time O(n), Space O(n)
"""

def left_right_difference(nums):
    total = sum(nums)
    left = 0
    answer = []
    for value in nums:
        total -= value
        answer.append(abs(left - total))
        left += value
    return answer

# ----------------------------------------------------------------------------
# PROBLEM 2.10: Contiguous Array
# LeetCode 525 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Treat 0 as -1 and remember the first index of each running balance.

Example:
Input: nums = [0,1,0]
Output: 2
Explanation: A longest balanced subarray is [0,1] or [1,0].

WHY ACCUMULATION / PREFIX SUM:
- This implementation demonstrates accumulation / prefix sum.
- This version is included to practice and recognize the accumulation / prefix sum pattern.

COMPLEXITY:
- Time O(n), Space O(n)
"""

def find_max_length(nums):
    first = {0: -1}
    balance = best = 0
    for i, value in enumerate(nums):
        balance += 1 if value == 1 else -1
        if balance in first:
            best = max(best, i - first[balance])
        else:
            first[balance] = i
    return best

# ============================================================================
# SECTION 3: RECURSION / EXHAUSTIVE SEARCH
# ============================================================================
"""
Solve a problem by calling the same logic on smaller states. Exhaustive recursion explores every choice.
"""

# ----------------------------------------------------------------------------
# PROBLEM 3.1: Fibonacci Number (Naive Recursion)
# LeetCode 509 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Return fib(n-1) + fib(n-2) with base cases 0 and 1.

Example:
Input: n = 4
Output: 3
Explanation: F(4) = F(3) + F(2) = 2 + 1.

WHY RECURSION / EXHAUSTIVE SEARCH:
- This implementation demonstrates recursion / exhaustive search.
- This version is included to practice and recognize the recursion / exhaustive search pattern.

COMPLEXITY:
- Time O(2^n), Space O(n)
"""

def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)

# ----------------------------------------------------------------------------
# PROBLEM 3.2: Climbing Stairs (Naive Recursion)
# LeetCode 70 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
At each step, recursively choose a 1-step or 2-step move.

Example:
Input: n = 3
Output: 3
Explanation: The three ways are 1+1+1, 1+2, and 2+1.

WHY RECURSION / EXHAUSTIVE SEARCH:
- This implementation demonstrates recursion / exhaustive search.
- This version is included to practice and recognize the recursion / exhaustive search pattern.

COMPLEXITY:
- Time O(2^n), Space O(n)
"""

def climb_stairs_recursive(n):
    if n <= 2:
        return n
    return climb_stairs_recursive(n - 1) + climb_stairs_recursive(n - 2)

# ----------------------------------------------------------------------------
# PROBLEM 3.3: Pow(x, n)
# LeetCode 50 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Recursively square the result for half the exponent.

Example:
Input: x = 2.0, n = 10
Output: 1024.0
Explanation: 2 raised to the power 10 is 1024.

WHY RECURSION / EXHAUSTIVE SEARCH:
- This implementation demonstrates recursion / exhaustive search.
- This version is included to practice and recognize the recursion / exhaustive search pattern.

COMPLEXITY:
- Time O(log n), Space O(log n)
"""

def my_pow_recursive(x, n):
    if n < 0:
        return 1 / my_pow_recursive(x, -n)
    if n == 0:
        return 1.0
    half = my_pow_recursive(x, n // 2)
    return half * half if n % 2 == 0 else half * half * x

# ----------------------------------------------------------------------------
# PROBLEM 3.4: Reverse Linked List (Recursive)
# LeetCode 206 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Reverse the rest of the list, then point the next node back to the current node.

Example:
Input: head = [1,2,3,4,5]
Output: [5,4,3,2,1]
Explanation: Every next pointer is reversed.

WHY RECURSION / EXHAUSTIVE SEARCH:
- This implementation demonstrates recursion / exhaustive search.
- This version is included to practice and recognize the recursion / exhaustive search pattern.

COMPLEXITY:
- Time O(n), Space O(n)
"""

def reverse_list_recursive(head):
    if head is None or head.next is None:
        return head
    new_head = reverse_list_recursive(head.next)
    head.next.next = head
    head.next = None
    return new_head

# ----------------------------------------------------------------------------
# PROBLEM 3.5: Merge Two Sorted Lists (Recursive)
# LeetCode 21 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Choose the smaller head, then recursively merge the remaining list.

Example:
Input: list1 = [1,2,4], list2 = [1,3,4]
Output: [1,1,2,3,4,4]
Explanation: The two sorted linked lists are merged in ascending order.

WHY RECURSION / EXHAUSTIVE SEARCH:
- This implementation demonstrates recursion / exhaustive search.
- This version is included to practice and recognize the recursion / exhaustive search pattern.

COMPLEXITY:
- Time O(n+m), Space O(n+m)
"""

def merge_two_lists_recursive(list1, list2):
    if list1 is None:
        return list2
    if list2 is None:
        return list1
    if list1.val <= list2.val:
        list1.next = merge_two_lists_recursive(list1.next, list2)
        return list1
    list2.next = merge_two_lists_recursive(list1, list2.next)
    return list2

# ----------------------------------------------------------------------------
# PROBLEM 3.6: Subsets
# LeetCode 78 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
For every number, recursively choose to include it or skip it.

Example:
Input: nums = [1,2,3]
Output: [[],[1],[2],[3],[1,2],[1,3],[2,3],[1,2,3]]
Explanation: The result contains every possible subset.

WHY RECURSION / EXHAUSTIVE SEARCH:
- This implementation demonstrates recursion / exhaustive search.
- This version is included to practice and recognize the recursion / exhaustive search pattern.

COMPLEXITY:
- Time O(n*2^n), Space O(n)
"""

def subsets(nums):
    answer = []
    current = []
    def search(index):
        if index == len(nums):
            answer.append(current.copy())
            return
        search(index + 1)
        current.append(nums[index])
        search(index + 1)
        current.pop()
    search(0)
    return answer

# ----------------------------------------------------------------------------
# PROBLEM 3.7: Permutations
# LeetCode 46 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Build each ordering by recursively choosing an unused number.

Example:
Input: nums = [1,2,3]
Output: Six different permutations
Explanation: Every possible ordering of the three values is generated.

WHY RECURSION / EXHAUSTIVE SEARCH:
- This implementation demonstrates recursion / exhaustive search.
- This version is included to practice and recognize the recursion / exhaustive search pattern.

COMPLEXITY:
- Time O(n*n!), Space O(n)
"""

def permute(nums):
    answer = []
    def search(path, remaining):
        if not remaining:
            answer.append(path)
            return
        for i, value in enumerate(remaining):
            search(path + [value], remaining[:i] + remaining[i + 1:])
    search([], nums)
    return answer

# ----------------------------------------------------------------------------
# PROBLEM 3.8: Combination Sum
# LeetCode 39 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Try each candidate recursively; the same candidate may be reused.

Example:
Input: candidates = [2,3,6,7], target = 7
Output: [[2,2,3],[7]]
Explanation: Both combinations add up to 7.

WHY RECURSION / EXHAUSTIVE SEARCH:
- This implementation demonstrates recursion / exhaustive search.
- This version is included to practice and recognize the recursion / exhaustive search pattern.

COMPLEXITY:
- Exponential, Space O(target)
"""

def combination_sum(candidates, target):
    answer = []
    def search(start, remaining, path):
        if remaining == 0:
            answer.append(path.copy())
            return
        for i in range(start, len(candidates)):
            value = candidates[i]
            if value <= remaining:
                path.append(value)
                search(i, remaining - value, path)
                path.pop()
    search(0, target, [])
    return answer

# ----------------------------------------------------------------------------
# PROBLEM 3.9: Generate Parentheses
# LeetCode 22 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Add '(' while available and ')' only when it keeps the string valid.

Example:
Input: n = 3
Output: ['((()))','(()())','(())()','()(())','()()()']
Explanation: These are all valid combinations of three pairs of parentheses.

WHY RECURSION / EXHAUSTIVE SEARCH:
- This implementation demonstrates recursion / exhaustive search.
- This version is included to practice and recognize the recursion / exhaustive search pattern.

COMPLEXITY:
- Time O(Catalan(n)), Space O(n)
"""

def generate_parenthesis(n):
    answer = []
    def search(text, opened, closed):
        if len(text) == 2 * n:
            answer.append(text)
            return
        if opened < n:
            search(text + '(', opened + 1, closed)
        if closed < opened:
            search(text + ')', opened, closed + 1)
    search('', 0, 0)
    return answer

# ----------------------------------------------------------------------------
# PROBLEM 3.10: Partition Equal Subset Sum (Exhaustive)
# LeetCode 416 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Recursively include or exclude each number until the target half is reached.

Example:
Input: nums = [1,5,11,5]
Output: True
Explanation: The array can be split into [1,5,5] and [11], both with sum 11.

WHY RECURSION / EXHAUSTIVE SEARCH:
- This implementation demonstrates recursion / exhaustive search.
- This version is included to practice and recognize the recursion / exhaustive search pattern.

COMPLEXITY:
- Time O(2^n), Space O(n)
"""

def can_partition_recursive(nums):
    total = sum(nums)
    if total % 2:
        return False
    target = total // 2
    def search(index, remaining):
        if remaining == 0:
            return True
        if index == len(nums) or remaining < 0:
            return False
        return search(index + 1, remaining) or search(index + 1, remaining - nums[index])
    return search(0, target)

# ============================================================================
# SECTION 4: GREEDY ALGORITHMS
# ============================================================================
"""
Make the best immediate choice and prove that it leads to a globally optimal answer.
"""

# ----------------------------------------------------------------------------
# PROBLEM 4.1: Best Time to Buy and Sell Stock II
# LeetCode 122 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Take every positive day-to-day price increase.

Example:
Input: prices = [7,1,5,3,6,4]
Output: 7
Explanation: Profit 4 from 1 to 5 and profit 3 from 3 to 6.

WHY GREEDY ALGORITHM:
- This implementation demonstrates greedy algorithms.
- This version is included to practice and recognize the greedy algorithm pattern.

COMPLEXITY:
- Time O(n), Space O(1)
"""

def max_profit_greedy(prices):
    profit = 0
    for i in range(1, len(prices)):
        profit += max(0, prices[i] - prices[i - 1])
    return profit

# ----------------------------------------------------------------------------
# PROBLEM 4.2: Jump Game
# LeetCode 55 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Maintain the farthest reachable index.

Example:
Input: nums = [2,3,1,1,4]
Output: True
Explanation: It is possible to jump from the first index to the last index.

WHY GREEDY ALGORITHM:
- This implementation demonstrates greedy algorithms.
- This version is included to practice and recognize the greedy algorithm pattern.

COMPLEXITY:
- Time O(n), Space O(1)
"""

def can_jump(nums):
    farthest = 0
    for i, jump in enumerate(nums):
        if i > farthest:
            return False
        farthest = max(farthest, i + jump)
    return True

# ----------------------------------------------------------------------------
# PROBLEM 4.3: Jump Game II
# LeetCode 45 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
At each jump boundary, choose the farthest next boundary reachable.

Example:
Input: nums = [2,3,1,1,4]
Output: 2
Explanation: Jump from index 0 to index 1, then to the final index.

WHY GREEDY ALGORITHM:
- This implementation demonstrates greedy algorithms.
- This version is included to practice and recognize the greedy algorithm pattern.

COMPLEXITY:
- Time O(n), Space O(1)
"""

def jump(nums):
    jumps = current_end = farthest = 0
    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])
        if i == current_end:
            jumps += 1
            current_end = farthest
    return jumps

# ----------------------------------------------------------------------------
# PROBLEM 4.4: Gas Station
# LeetCode 134 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
When the running fuel becomes negative, discard all starts in that failed segment.

Example:
Input: gas = [1,2,3,4,5], cost = [3,4,5,1,2]
Output: 3
Explanation: Starting at station 3 allows completion of the full circuit.

WHY GREEDY ALGORITHM:
- This implementation demonstrates greedy algorithms.
- This version is included to practice and recognize the greedy algorithm pattern.

COMPLEXITY:
- Time O(n), Space O(1)
"""

def can_complete_circuit(gas, cost):
    if sum(gas) < sum(cost):
        return -1
    start = tank = 0
    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        if tank < 0:
            start = i + 1
            tank = 0
    return start

# ----------------------------------------------------------------------------
# PROBLEM 4.5: Assign Cookies
# LeetCode 455 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Give the smallest sufficient cookie to the least greedy remaining child.

Example:
Input: g = [1,2,3], s = [1,1]
Output: 1
Explanation: Only one child can receive a cookie large enough.

WHY GREEDY ALGORITHM:
- This implementation demonstrates greedy algorithms.
- This version is included to practice and recognize the greedy algorithm pattern.

COMPLEXITY:
- Time O(n log n + m log m), Space O(1)
"""

def find_content_children(g, s):
    g.sort(); s.sort()
    child = cookie = 0
    while child < len(g) and cookie < len(s):
        if s[cookie] >= g[child]:
            child += 1
        cookie += 1
    return child

# ----------------------------------------------------------------------------
# PROBLEM 4.6: Non-overlapping Intervals
# LeetCode 435 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Keep intervals that finish earliest, removing later-ending conflicts.

Example:
Input: intervals = [[1,2],[2,3],[3,4],[1,3]]
Output: 1
Explanation: Removing [1,3] leaves three non-overlapping intervals.

WHY GREEDY ALGORITHM:
- This implementation demonstrates greedy algorithms.
- This version is included to practice and recognize the greedy algorithm pattern.

COMPLEXITY:
- Time O(n log n), Space O(1)
"""

def erase_overlap_intervals(intervals):
    intervals.sort(key=lambda interval: interval[1])
    removed = 0
    end = float('-inf')
    for start, finish in intervals:
        if start < end:
            removed += 1
        else:
            end = finish
    return removed

# ----------------------------------------------------------------------------
# PROBLEM 4.7: Minimum Number of Arrows to Burst Balloons
# LeetCode 452 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Shoot at the earliest ending balloon to cover as many overlapping balloons as possible.

Example:
Input: points = [[10,16],[2,8],[1,6],[7,12]]
Output: 2
Explanation: Two arrows are enough to burst all balloons.

WHY GREEDY ALGORITHM:
- This implementation demonstrates greedy algorithms.
- This version is included to practice and recognize the greedy algorithm pattern.

COMPLEXITY:
- Time O(n log n), Space O(1)
"""

def find_min_arrow_shots(points):
    if not points:
        return 0
    points.sort(key=lambda point: point[1])
    arrows = 1
    end = points[0][1]
    for start, finish in points[1:]:
        if start > end:
            arrows += 1
            end = finish
    return arrows

# ----------------------------------------------------------------------------
# PROBLEM 4.8: Partition Labels
# LeetCode 763 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
End a partition when the current index reaches the farthest last occurrence seen.

Example:
Input: s = 'ababcbacadefegdehijhklij'
Output: [9,7,8]
Explanation: Each letter appears in at most one partition.

WHY GREEDY ALGORITHM:
- This implementation demonstrates greedy algorithms.
- This version is included to practice and recognize the greedy algorithm pattern.

COMPLEXITY:
- Time O(n), Space O(1)
"""

def partition_labels(s):
    last = {ch: i for i, ch in enumerate(s)}
    answer = []
    start = end = 0
    for i, ch in enumerate(s):
        end = max(end, last[ch])
        if i == end:
            answer.append(end - start + 1)
            start = i + 1
    return answer

# ----------------------------------------------------------------------------
# PROBLEM 4.9: Lemonade Change
# LeetCode 860 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Always preserve smaller bills and give change using the largest useful bill first.

Example:
Input: bills = [5,5,5,10,20]
Output: True
Explanation: Correct change can be given to every customer.

WHY GREEDY ALGORITHM:
- This implementation demonstrates greedy algorithms.
- This version is included to practice and recognize the greedy algorithm pattern.

COMPLEXITY:
- Time O(n), Space O(1)
"""

def lemonade_change(bills):
    five = ten = 0
    for bill in bills:
        if bill == 5:
            five += 1
        elif bill == 10:
            if five == 0: return False
            five -= 1; ten += 1
        else:
            if ten and five:
                ten -= 1; five -= 1
            elif five >= 3:
                five -= 3
            else:
                return False
    return True

# ----------------------------------------------------------------------------
# PROBLEM 4.10: Candy
# LeetCode 135 (Hard)
# ----------------------------------------------------------------------------
"""
QUESTION:
Scan left-to-right and right-to-left, satisfying both neighbor constraints.

Example:
Input: ratings = [1,0,2]
Output: 5
Explanation: A valid distribution is [2,1,2].

WHY GREEDY ALGORITHM:
- This implementation demonstrates greedy algorithms.
- This version is included to practice and recognize the greedy algorithm pattern.

COMPLEXITY:
- Time O(n), Space O(n)
"""

def candy(ratings):
    n = len(ratings)
    candies = [1] * n
    for i in range(1, n):
        if ratings[i] > ratings[i - 1]:
            candies[i] = candies[i - 1] + 1
    for i in range(n - 2, -1, -1):
        if ratings[i] > ratings[i + 1]:
            candies[i] = max(candies[i], candies[i + 1] + 1)
    return sum(candies)

# ============================================================================
# SECTION 5: DIVIDE AND CONQUER
# ============================================================================
"""
Split the input into smaller independent parts, solve them, and combine the answers.
"""

# ----------------------------------------------------------------------------
# PROBLEM 5.1: Merge Two Sorted Lists (Divide and Conquer Style)
# LeetCode 21 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Recursively solve after choosing the smaller first node.

Example:
Input: list1 = [1,2,4], list2 = [1,3,4]
Output: [1,1,2,3,4,4]
Explanation: The two sorted linked lists are merged in ascending order.

WHY DIVIDE AND CONQUER:
- This implementation demonstrates divide and conquer.
- This version is included to practice and recognize the divide and conquer pattern.

COMPLEXITY:
- Time O(n+m), Space O(n+m)
"""

def merge_two_lists_dc(a, b):
    if not a: return b
    if not b: return a
    if a.val <= b.val:
        a.next = merge_two_lists_dc(a.next, b)
        return a
    b.next = merge_two_lists_dc(a, b.next)
    return b

# ----------------------------------------------------------------------------
# PROBLEM 5.2: Merge k Sorted Lists
# LeetCode 23 (Hard)
# ----------------------------------------------------------------------------
"""
QUESTION:
Divide the list collection in half and merge the two solved halves.

Example:
Input: lists = [[1,4,5],[1,3,4],[2,6]]
Output: [1,1,2,3,4,4,5,6]
Explanation: All linked lists are merged into one sorted list.

WHY DIVIDE AND CONQUER:
- This implementation demonstrates divide and conquer.
- This version is included to practice and recognize the divide and conquer pattern.

COMPLEXITY:
- Time O(N log k), Space O(log k)
"""

def merge_k_lists(lists):
    def merge(a, b):
        dummy = tail = ListNode(0)
        while a and b:
            if a.val <= b.val:
                tail.next, a = a, a.next
            else:
                tail.next, b = b, b.next
            tail = tail.next
        tail.next = a or b
        return dummy.next
    while len(lists) > 1:
        merged = []
        for i in range(0, len(lists), 2):
            merged.append(merge(lists[i], lists[i + 1] if i + 1 < len(lists) else None))
        lists = merged
    return lists[0] if lists else None

# ----------------------------------------------------------------------------
# PROBLEM 5.3: Maximum Subarray (Divide and Conquer)
# LeetCode 53 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Maximum lies fully left, fully right, or crosses the midpoint.

Example:
Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6
Explanation: [4,-1,2,1] has the largest sum, which is 6.

WHY DIVIDE AND CONQUER:
- This implementation demonstrates divide and conquer.
- This version is included to practice and recognize the divide and conquer pattern.

COMPLEXITY:
- Time O(n log n), Space O(log n)
"""

def max_subarray_divide_conquer(nums):
    def solve(left, right):
        if left == right:
            return nums[left]
        mid = (left + right) // 2
        best_left = total = float('-inf')
        running = 0
        for i in range(mid, left - 1, -1):
            running += nums[i]; best_left = max(best_left, running)
        best_right = float('-inf'); running = 0
        for i in range(mid + 1, right + 1):
            running += nums[i]; best_right = max(best_right, running)
        return max(solve(left, mid), solve(mid + 1, right), best_left + best_right)
    return solve(0, len(nums) - 1)

# ----------------------------------------------------------------------------
# PROBLEM 5.4: Pow(x, n) (Fast Power)
# LeetCode 50 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Divide the exponent by two, solve once, then square.

Example:
Input: x = 2.0, n = 10
Output: 1024.0
Explanation: 2 raised to the power 10 is 1024.

WHY DIVIDE AND CONQUER:
- This implementation demonstrates divide and conquer.
- This version is included to practice and recognize the divide and conquer pattern.

COMPLEXITY:
- Time O(log n), Space O(log n)
"""

def my_pow_dc(x, n):
    if n < 0: return 1 / my_pow_dc(x, -n)
    if n == 0: return 1.0
    half = my_pow_dc(x, n // 2)
    return half * half * (x if n % 2 else 1)

# ----------------------------------------------------------------------------
# PROBLEM 5.5: Majority Element
# LeetCode 169 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Find majority candidates in both halves and count them when candidates differ.

Example:
Input: nums = [2,2,1,1,1,2,2]
Output: 2
Explanation: The value 2 appears more than half the time.

WHY DIVIDE AND CONQUER:
- This implementation demonstrates divide and conquer.
- This version is included to practice and recognize the divide and conquer pattern.

COMPLEXITY:
- Time O(n log n), Space O(log n)
"""

def majority_element_dc(nums):
    def solve(left, right):
        if left == right: return nums[left]
        mid = (left + right) // 2
        a = solve(left, mid); b = solve(mid + 1, right)
        if a == b: return a
        count_a = sum(nums[i] == a for i in range(left, right + 1))
        count_b = sum(nums[i] == b for i in range(left, right + 1))
        return a if count_a > count_b else b
    return solve(0, len(nums) - 1)

# ----------------------------------------------------------------------------
# PROBLEM 5.6: Sort an Array (Merge Sort)
# LeetCode 912 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Sort the left and right halves, then merge them.

Example:
Input: nums = [5,2,3,1]
Output: [1,2,3,5]
Explanation: The array is sorted in ascending order.

WHY DIVIDE AND CONQUER:
- This implementation demonstrates divide and conquer.
- This version is included to practice and recognize the divide and conquer pattern.

COMPLEXITY:
- Time O(n log n), Space O(n)
"""

def sort_array_merge(nums):
    if len(nums) <= 1: return nums
    mid = len(nums) // 2
    left = sort_array_merge(nums[:mid])
    right = sort_array_merge(nums[mid:])
    answer = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]: answer.append(left[i]); i += 1
        else: answer.append(right[j]); j += 1
    return answer + left[i:] + right[j:]

# ----------------------------------------------------------------------------
# PROBLEM 5.7: Search a 2D Matrix II
# LeetCode 240 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Discard one row or one column after each comparison from the top-right corner.

Example:
Input: matrix = [[1,4,7],[2,5,8],[3,6,9]], target = 5
Output: True
Explanation: The target 5 exists in the matrix.

WHY DIVIDE AND CONQUER:
- This implementation demonstrates divide and conquer.
- This version is included to practice and recognize the divide and conquer pattern.

COMPLEXITY:
- Time O(m+n), Space O(1)
"""

def search_matrix(matrix, target):
    row, col = 0, len(matrix[0]) - 1
    while row < len(matrix) and col >= 0:
        if matrix[row][col] == target: return True
        if matrix[row][col] > target: col -= 1
        else: row += 1
    return False

# ----------------------------------------------------------------------------
# PROBLEM 5.8: Different Ways to Add Parentheses
# LeetCode 241 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Split at each operator, solve both sides, and combine every result pair.

Example:
Input: expression = '2-1-1'
Output: [0,2]
Explanation: Different parenthesizations produce 0 and 2.

WHY DIVIDE AND CONQUER:
- This implementation demonstrates divide and conquer.
- This version is included to practice and recognize the divide and conquer pattern.

COMPLEXITY:
- Exponential, Space exponential
"""

def diff_ways_to_compute(expression):
    answer = []
    for i, ch in enumerate(expression):
        if ch in '+-*':
            left = diff_ways_to_compute(expression[:i])
            right = diff_ways_to_compute(expression[i + 1:])
            for a in left:
                for b in right:
                    answer.append(a + b if ch == '+' else a - b if ch == '-' else a * b)
    return answer or [int(expression)]

# ----------------------------------------------------------------------------
# PROBLEM 5.9: Construct Quad Tree
# LeetCode 427 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Divide the grid into four quadrants until each region is uniform.

Example:
Input: grid = [[0,1],[1,0]]
Output: A quad tree
Explanation: The grid is recursively divided until each region is uniform.

WHY DIVIDE AND CONQUER:
- This implementation demonstrates divide and conquer.
- This version is included to practice and recognize the divide and conquer pattern.

COMPLEXITY:
- Time O(n^2 log n), Space O(log n)
"""

def construct_quad_tree(grid):
    def build(r, c, size):
        value = grid[r][c]
        if all(grid[i][j] == value for i in range(r, r + size) for j in range(c, c + size)):
            return Node(value == 1, True)
        half = size // 2
        return Node(True, False,
                    build(r, c, half), build(r, c + half, half),
                    build(r + half, c, half), build(r + half, c + half, half))
    return build(0, 0, len(grid))

# ----------------------------------------------------------------------------
# PROBLEM 5.10: Reverse Bits
# LeetCode 190 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Recursively divide the 32-bit word into halves and swap their positions.

Example:
Input: n = 00000010100101000001111010011100
Output: 964176192
Explanation: The 32 bits are returned in reverse order.

WHY DIVIDE AND CONQUER:
- This implementation demonstrates divide and conquer.
- This version is included to practice and recognize the divide and conquer pattern.

COMPLEXITY:
- Time O(32), Space O(log 32)
"""

def reverse_bits_dc(n):
    def solve(value, bits):
        if bits == 1: return value & 1
        half = bits // 2
        low_mask = (1 << half) - 1
        low = solve(value & low_mask, half)
        high = solve(value >> half, half)
        return (low << half) | high
    return solve(n, 32)

# ============================================================================
# SECTION 6: MEMOIZATION (TOP-DOWN DP)
# ============================================================================
"""
Use recursion but cache solved states so the same subproblem is not recalculated.
"""

# ----------------------------------------------------------------------------
# PROBLEM 6.1: Climbing Stairs
# LeetCode 70 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Cache the number of ways for each remaining stair count.

Example:
Input: n = 3
Output: 3
Explanation: The three ways are 1+1+1, 1+2, and 2+1.

WHY MEMOIZATION:
- This implementation demonstrates memoization (top-down dp).
- This version is included to practice and recognize the memoization pattern.

COMPLEXITY:
- Time O(n), Space O(n)
"""

def climb_stairs_memo(n):
    memo = {}
    def solve(step):
        if step <= 2: return step
        if step not in memo:
            memo[step] = solve(step - 1) + solve(step - 2)
        return memo[step]
    return solve(n)

# ----------------------------------------------------------------------------
# PROBLEM 6.2: Fibonacci Number
# LeetCode 509 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Cache each Fibonacci value after it is first calculated.

Example:
Input: n = 4
Output: 3
Explanation: F(4) = F(3) + F(2) = 2 + 1.

WHY MEMOIZATION:
- This implementation demonstrates memoization (top-down dp).
- This version is included to practice and recognize the memoization pattern.

COMPLEXITY:
- Time O(n), Space O(n)
"""

def fib_memo(n):
    memo = {0: 0, 1: 1}
    def solve(k):
        if k not in memo:
            memo[k] = solve(k - 1) + solve(k - 2)
        return memo[k]
    return solve(n)

# ----------------------------------------------------------------------------
# PROBLEM 6.3: House Robber
# LeetCode 198 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Cache the best money obtainable starting from each house.

Example:
Input: nums = [1,2,3,1]
Output: 4
Explanation: Rob houses with values 1 and 3.

WHY MEMOIZATION:
- This implementation demonstrates memoization (top-down dp).
- This version is included to practice and recognize the memoization pattern.

COMPLEXITY:
- Time O(n), Space O(n)
"""

def rob_memo(nums):
    memo = {}
    def solve(i):
        if i >= len(nums): return 0
        if i not in memo:
            memo[i] = max(solve(i + 1), nums[i] + solve(i + 2))
        return memo[i]
    return solve(0)

# ----------------------------------------------------------------------------
# PROBLEM 6.4: Coin Change
# LeetCode 322 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Cache the minimum number of coins needed for every remaining amount.

Example:
Input: coins = [1,2,5], amount = 11
Output: 3
Explanation: 11 can be formed using 5 + 5 + 1.

WHY MEMOIZATION:
- This implementation demonstrates memoization (top-down dp).
- This version is included to practice and recognize the memoization pattern.

COMPLEXITY:
- Time O(amount*coins), Space O(amount)
"""

def coin_change_memo(coins, amount):
    memo = {0: 0}
    def solve(remaining):
        if remaining < 0: return float('inf')
        if remaining not in memo:
            memo[remaining] = 1 + min(solve(remaining - coin) for coin in coins)
        return memo[remaining]
    answer = solve(amount)
    return -1 if answer == float('inf') else answer

# ----------------------------------------------------------------------------
# PROBLEM 6.5: Partition Equal Subset Sum
# LeetCode 416 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Cache whether a target can be formed from a given index.

Example:
Input: nums = [1,5,11,5]
Output: True
Explanation: The array can be split into [1,5,5] and [11], both with sum 11.

WHY MEMOIZATION:
- This implementation demonstrates memoization (top-down dp).
- This version is included to practice and recognize the memoization pattern.

COMPLEXITY:
- Time O(n*sum), Space O(n*sum)
"""

def can_partition_memo(nums):
    total = sum(nums)
    if total % 2: return False
    memo = {}
    def solve(i, remaining):
        if remaining == 0: return True
        if i == len(nums) or remaining < 0: return False
        key = (i, remaining)
        if key not in memo:
            memo[key] = solve(i + 1, remaining) or solve(i + 1, remaining - nums[i])
        return memo[key]
    return solve(0, total // 2)

# ----------------------------------------------------------------------------
# PROBLEM 6.6: 0/1 Knapsack Style - Ones and Zeroes
# LeetCode 474 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Cache the best subset size for each index and remaining zero/one capacities.

Example:
Input: strs = ['10','0001','111001','1','0'], m = 5, n = 3
Output: 4
Explanation: A largest valid subset contains four strings.

WHY MEMOIZATION:
- This implementation demonstrates memoization (top-down dp).
- This version is included to practice and recognize the memoization pattern.

COMPLEXITY:
- Time O(n*m*k), Space O(n*m*k)
"""

def find_max_form_memo(strs, m, n):
    memo = {}
    def solve(i, zeros, ones):
        if i == len(strs): return 0
        key = (i, zeros, ones)
        if key in memo: return memo[key]
        z = strs[i].count('0'); o = len(strs[i]) - z
        best = solve(i + 1, zeros, ones)
        if z <= zeros and o <= ones:
            best = max(best, 1 + solve(i + 1, zeros - z, ones - o))
        memo[key] = best
        return best
    return solve(0, m, n)

# ----------------------------------------------------------------------------
# PROBLEM 6.7: Edit Distance
# LeetCode 72 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Cache the minimum edits needed from each pair of string indices.

Example:
Input: word1 = 'horse', word2 = 'ros'
Output: 3
Explanation: Three insert, delete, or replace operations are required.

WHY MEMOIZATION:
- This implementation demonstrates memoization (top-down dp).
- This version is included to practice and recognize the memoization pattern.

COMPLEXITY:
- Time O(m*n), Space O(m*n)
"""

def min_distance_memo(word1, word2):
    memo = {}
    def solve(i, j):
        if i == len(word1): return len(word2) - j
        if j == len(word2): return len(word1) - i
        key = (i, j)
        if key not in memo:
            if word1[i] == word2[j]:
                memo[key] = solve(i + 1, j + 1)
            else:
                memo[key] = 1 + min(solve(i + 1, j), solve(i, j + 1), solve(i + 1, j + 1))
        return memo[key]
    return solve(0, 0)

# ----------------------------------------------------------------------------
# PROBLEM 6.8: Longest Common Subsequence
# LeetCode 1143 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Cache the LCS length for each pair of positions.

Example:
Input: text1 = 'abcde', text2 = 'ace'
Output: 3
Explanation: 'ace' is the longest common subsequence.

WHY MEMOIZATION:
- This implementation demonstrates memoization (top-down dp).
- This version is included to practice and recognize the memoization pattern.

COMPLEXITY:
- Time O(m*n), Space O(m*n)
"""

def longest_common_subsequence_memo(text1, text2):
    memo = {}
    def solve(i, j):
        if i == len(text1) or j == len(text2): return 0
        key = (i, j)
        if key not in memo:
            if text1[i] == text2[j]: memo[key] = 1 + solve(i + 1, j + 1)
            else: memo[key] = max(solve(i + 1, j), solve(i, j + 1))
        return memo[key]
    return solve(0, 0)

# ----------------------------------------------------------------------------
# PROBLEM 6.9: Word Break
# LeetCode 139 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Cache whether the suffix beginning at each index can be segmented.

Example:
Input: s = 'leetcode', wordDict = ['leet','code']
Output: True
Explanation: The string can be split as 'leet' + 'code'.

WHY MEMOIZATION:
- This implementation demonstrates memoization (top-down dp).
- This version is included to practice and recognize the memoization pattern.

COMPLEXITY:
- Time O(n^2), Space O(n)
"""

def word_break_memo(s, word_dict):
    words = set(word_dict)
    memo = {}
    def solve(i):
        if i == len(s): return True
        if i not in memo:
            memo[i] = any(s[i:j] in words and solve(j) for j in range(i + 1, len(s) + 1))
        return memo[i]
    return solve(0)

# ----------------------------------------------------------------------------
# PROBLEM 6.10: Unique Paths
# LeetCode 62 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Cache the number of paths from every grid position to the destination.

Example:
Input: m = 3, n = 7
Output: 28
Explanation: There are 28 paths from the top-left to the bottom-right corner.

WHY MEMOIZATION:
- This implementation demonstrates memoization (top-down dp).
- This version is included to practice and recognize the memoization pattern.

COMPLEXITY:
- Time O(m*n), Space O(m*n)
"""

def unique_paths_memo(m, n):
    memo = {}
    def solve(row, col):
        if row == m - 1 or col == n - 1: return 1
        key = (row, col)
        if key not in memo:
            memo[key] = solve(row + 1, col) + solve(row, col + 1)
        return memo[key]
    return solve(0, 0)

# ============================================================================
# SECTION 7: DYNAMIC PROGRAMMING (BOTTOM-UP)
# ============================================================================
"""
Store answers to smaller subproblems in a table and build toward the final answer.
"""

# ----------------------------------------------------------------------------
# PROBLEM 7.1: Climbing Stairs
# LeetCode 70 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Build the next number of ways from the previous two.

Example:
Input: n = 3
Output: 3
Explanation: The three ways are 1+1+1, 1+2, and 2+1.

WHY DYNAMIC PROGRAMMING:
- This implementation demonstrates dynamic programming (bottom-up).
- This version is included to practice and recognize the dynamic programming pattern.

COMPLEXITY:
- Time O(n), Space O(1)
"""

def climb_stairs_dp(n):
    if n <= 2: return n
    first, second = 1, 2
    for _ in range(3, n + 1):
        first, second = second, first + second
    return second

# ----------------------------------------------------------------------------
# PROBLEM 7.2: Fibonacci Number
# LeetCode 509 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
Iteratively build Fibonacci numbers from 0 and 1.

Example:
Input: n = 4
Output: 3
Explanation: F(4) = F(3) + F(2) = 2 + 1.

WHY DYNAMIC PROGRAMMING:
- This implementation demonstrates dynamic programming (bottom-up).
- This version is included to practice and recognize the dynamic programming pattern.

COMPLEXITY:
- Time O(n), Space O(1)
"""

def fib_dp(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

# ----------------------------------------------------------------------------
# PROBLEM 7.3: House Robber
# LeetCode 198 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
At each house, choose between skipping it and taking it plus the best two houses back.

Example:
Input: nums = [1,2,3,1]
Output: 4
Explanation: Rob houses with values 1 and 3.

WHY DYNAMIC PROGRAMMING:
- This implementation demonstrates dynamic programming (bottom-up).
- This version is included to practice and recognize the dynamic programming pattern.

COMPLEXITY:
- Time O(n), Space O(1)
"""

def rob_dp(nums):
    previous_two = previous_one = 0
    for money in nums:
        previous_two, previous_one = previous_one, max(previous_one, previous_two + money)
    return previous_one

# ----------------------------------------------------------------------------
# PROBLEM 7.4: Coin Change
# LeetCode 322 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
dp[x] stores the minimum coins needed to make amount x.

Example:
Input: coins = [1,2,5], amount = 11
Output: 3
Explanation: 11 can be formed using 5 + 5 + 1.

WHY DYNAMIC PROGRAMMING:
- This implementation demonstrates dynamic programming (bottom-up).
- This version is included to practice and recognize the dynamic programming pattern.

COMPLEXITY:
- Time O(amount*coins), Space O(amount)
"""

def coin_change_dp(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for current in range(1, amount + 1):
        for coin in coins:
            if coin <= current:
                dp[current] = min(dp[current], 1 + dp[current - coin])
    return -1 if dp[amount] == float('inf') else dp[amount]

# ----------------------------------------------------------------------------
# PROBLEM 7.5: Partition Equal Subset Sum
# LeetCode 416 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Store all subset sums reachable up to half of the total.

Example:
Input: nums = [1,5,11,5]
Output: True
Explanation: The array can be split into [1,5,5] and [11], both with sum 11.

WHY DYNAMIC PROGRAMMING:
- This implementation demonstrates dynamic programming (bottom-up).
- This version is included to practice and recognize the dynamic programming pattern.

COMPLEXITY:
- Time O(n*sum), Space O(sum)
"""

def can_partition_dp(nums):
    total = sum(nums)
    if total % 2: return False
    target = total // 2
    possible = {0}
    for value in nums:
        possible |= {current + value for current in possible if current + value <= target}
    return target in possible

# ----------------------------------------------------------------------------
# PROBLEM 7.6: Ones and Zeroes (0/1 Knapsack)
# LeetCode 474 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Update capacities backward so each string is used at most once.

Example:
Input: strs = ['10','0001','111001','1','0'], m = 5, n = 3
Output: 4
Explanation: A largest valid subset contains four strings.

WHY DYNAMIC PROGRAMMING:
- This implementation demonstrates dynamic programming (bottom-up).
- This version is included to practice and recognize the dynamic programming pattern.

COMPLEXITY:
- Time O(len(strs)*m*n), Space O(m*n)
"""

def find_max_form_dp(strs, m, n):
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for text in strs:
        zeros = text.count('0'); ones = len(text) - zeros
        for z in range(m, zeros - 1, -1):
            for o in range(n, ones - 1, -1):
                dp[z][o] = max(dp[z][o], 1 + dp[z - zeros][o - ones])
    return dp[m][n]

# ----------------------------------------------------------------------------
# PROBLEM 7.7: Edit Distance
# LeetCode 72 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
dp[i][j] stores edits needed to convert the first i characters into the first j characters.

Example:
Input: word1 = 'horse', word2 = 'ros'
Output: 3
Explanation: Three insert, delete, or replace operations are required.

WHY DYNAMIC PROGRAMMING:
- This implementation demonstrates dynamic programming (bottom-up).
- This version is included to practice and recognize the dynamic programming pattern.

COMPLEXITY:
- Time O(m*n), Space O(m*n)
"""

def min_distance_dp(word1, word2):
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1): dp[i][0] = i
    for j in range(n + 1): dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]: dp[i][j] = dp[i - 1][j - 1]
            else: dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])
    return dp[m][n]

# ----------------------------------------------------------------------------
# PROBLEM 7.8: Longest Common Subsequence
# LeetCode 1143 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Build LCS values for every pair of prefixes.

Example:
Input: text1 = 'abcde', text2 = 'ace'
Output: 3
Explanation: 'ace' is the longest common subsequence.

WHY DYNAMIC PROGRAMMING:
- This implementation demonstrates dynamic programming (bottom-up).
- This version is included to practice and recognize the dynamic programming pattern.

COMPLEXITY:
- Time O(m*n), Space O(m*n)
"""

def longest_common_subsequence_dp(text1, text2):
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]: dp[i][j] = 1 + dp[i - 1][j - 1]
            else: dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]

# ----------------------------------------------------------------------------
# PROBLEM 7.9: Unique Paths
# LeetCode 62 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Each cell's path count equals paths from above plus paths from the left.

Example:
Input: m = 3, n = 7
Output: 28
Explanation: There are 28 paths from the top-left to the bottom-right corner.

WHY DYNAMIC PROGRAMMING:
- This implementation demonstrates dynamic programming (bottom-up).
- This version is included to practice and recognize the dynamic programming pattern.

COMPLEXITY:
- Time O(m*n), Space O(n)
"""

def unique_paths_dp(m, n):
    dp = [1] * n
    for _ in range(1, m):
        for col in range(1, n):
            dp[col] += dp[col - 1]
    return dp[-1]

# ----------------------------------------------------------------------------
# PROBLEM 7.10: Longest Increasing Subsequence
# LeetCode 300 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
dp[i] stores the longest increasing subsequence ending at index i.

Example:
Input: nums = [10,9,2,5,3,7,101,18]
Output: 4
Explanation: One longest increasing subsequence is [2,3,7,101].

WHY DYNAMIC PROGRAMMING:
- This implementation demonstrates dynamic programming (bottom-up).
- This version is included to practice and recognize the dynamic programming pattern.

COMPLEXITY:
- Time O(n^2), Space O(n)
"""

def length_of_lis_dp(nums):
    dp = [1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)

# ============================================================================
# SECTION 8: KADANE'S ALGORITHM
# ============================================================================
"""
A one-pass dynamic-programming technique for best contiguous segments. Decide whether to extend the current segment or start again.
"""

# ----------------------------------------------------------------------------
# PROBLEM 8.1: Maximum Subarray
# LeetCode 53 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Track the best subarray ending here and the best seen anywhere.

Example:
Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6
Explanation: [4,-1,2,1] has the largest sum, which is 6.

WHY KADANE'S ALGORITHM:
- This implementation demonstrates kadane's algorithm.
- This version is included to practice and recognize the kadane's algorithm pattern.

COMPLEXITY:
- Time O(n), Space O(1)
"""

def max_subarray_kadane(nums):
    current = best = nums[0]
    for value in nums[1:]:
        current = max(value, current + value)
        best = max(best, current)
    return best

# ----------------------------------------------------------------------------
# PROBLEM 8.2: Maximum Product Subarray
# LeetCode 152 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Track both maximum and minimum products because a negative value can swap their roles.

Example:
Input: nums = [2,3,-2,4]
Output: 6
Explanation: The subarray [2,3] has the largest product.

WHY KADANE'S ALGORITHM:
- This implementation demonstrates kadane's algorithm.
- This version is included to practice and recognize the kadane's algorithm pattern.

COMPLEXITY:
- Time O(n), Space O(1)
"""

def max_product_kadane(nums):
    current_max = current_min = answer = nums[0]
    for value in nums[1:]:
        if value < 0:
            current_max, current_min = current_min, current_max
        current_max = max(value, current_max * value)
        current_min = min(value, current_min * value)
        answer = max(answer, current_max)
    return answer

# ----------------------------------------------------------------------------
# PROBLEM 8.3: Maximum Sum Circular Subarray
# LeetCode 918 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Compare normal maximum with total sum minus the minimum subarray.

Example:
Input: nums = [1,-2,3,-2]
Output: 3
Explanation: The maximum circular subarray sum is produced by [3].

WHY KADANE'S ALGORITHM:
- This implementation demonstrates kadane's algorithm.
- This version is included to practice and recognize the kadane's algorithm pattern.

COMPLEXITY:
- Time O(n), Space O(1)
"""

def max_subarray_sum_circular(nums):
    total = 0
    current_max = current_min = 0
    best_max = float('-inf'); best_min = float('inf')
    for value in nums:
        current_max = max(value, current_max + value)
        best_max = max(best_max, current_max)
        current_min = min(value, current_min + value)
        best_min = min(best_min, current_min)
        total += value
    return best_max if best_max < 0 else max(best_max, total - best_min)

# ----------------------------------------------------------------------------
# PROBLEM 8.4: Best Time to Buy and Sell Stock
# LeetCode 121 (Easy)
# ----------------------------------------------------------------------------
"""
QUESTION:
This is Kadane-like: maintain the cheapest price and best ending profit.

Example:
Input: prices = [7,1,5,3,6,4]
Output: 5
Explanation: Buy at 1 and sell at 6 for a profit of 5.

WHY KADANE'S ALGORITHM:
- This implementation demonstrates kadane's algorithm.
- This version is included to practice and recognize the kadane's algorithm pattern.

COMPLEXITY:
- Time O(n), Space O(1)
"""

def max_profit_kadane(prices):
    minimum = prices[0]
    best = 0
    for price in prices[1:]:
        best = max(best, price - minimum)
        minimum = min(minimum, price)
    return best

# ----------------------------------------------------------------------------
# PROBLEM 8.5: Maximum Absolute Sum of Any Subarray
# LeetCode 1749 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Track both maximum and minimum subarray sums ending at each position.

Example:
Input: nums = [1,-3,2,3,-4]
Output: 5
Explanation: The subarray [2,3] has absolute sum 5.

WHY KADANE'S ALGORITHM:
- This implementation demonstrates kadane's algorithm.
- This version is included to practice and recognize the kadane's algorithm pattern.

COMPLEXITY:
- Time O(n), Space O(1)
"""

def max_absolute_sum(nums):
    current_max = current_min = answer = 0
    for value in nums:
        current_max = max(value, current_max + value)
        current_min = min(value, current_min + value)
        answer = max(answer, abs(current_max), abs(current_min))
    return answer

# ----------------------------------------------------------------------------
# PROBLEM 8.6: Maximum Subarray Sum with One Deletion
# LeetCode 1186 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Track best ending sum with zero deletions and with one deletion.

Example:
Input: arr = [1,-2,0,3]
Output: 4
Explanation: Delete -2 and use [1,0,3].

WHY KADANE'S ALGORITHM:
- This implementation demonstrates kadane's algorithm.
- This version is included to practice and recognize the kadane's algorithm pattern.

COMPLEXITY:
- Time O(n), Space O(1)
"""

def maximum_sum_one_deletion(arr):
    keep = arr[0]
    delete = float('-inf')
    answer = arr[0]
    for value in arr[1:]:
        delete = max(delete + value, keep)
        keep = max(value, keep + value)
        answer = max(answer, keep, delete)
    return answer

# ----------------------------------------------------------------------------
# PROBLEM 8.7: K-Concatenation Maximum Sum
# LeetCode 1191 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Use Kadane on one/two copies and add middle total sums when beneficial.

Example:
Input: arr = [1,2], k = 3
Output: 9
Explanation: Three concatenated copies have total maximum sum 9.

WHY KADANE'S ALGORITHM:
- This implementation demonstrates kadane's algorithm.
- This version is included to practice and recognize the kadane's algorithm pattern.

COMPLEXITY:
- Time O(n), Space O(1)
"""

def k_concatenation_max_sum(arr, k):
    mod = 10**9 + 7
    def kadane(values):
        current = best = 0
        for value in values:
            current = max(0, current + value)
            best = max(best, current)
        return best
    if k == 1: return kadane(arr) % mod
    answer = kadane(arr + arr)
    if sum(arr) > 0: answer += (k - 2) * sum(arr)
    return answer % mod

# ----------------------------------------------------------------------------
# PROBLEM 8.8: Maximum Sum of Two Non-Overlapping Subarrays
# LeetCode 1031 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Use running best fixed-length segment sums while scanning the second segment.

Example:
Input: nums = [0,6,5,2,2,5,1,9,4], firstLen = 1, secondLen = 2
Output: 20
Explanation: Two non-overlapping subarrays can produce total sum 20.

WHY KADANE'S ALGORITHM:
- This implementation demonstrates kadane's algorithm.
- This version is included to practice and recognize the kadane's algorithm pattern.

COMPLEXITY:
- Time O(n), Space O(n)
"""

def max_sum_two_no_overlap(nums, first_len, second_len):
    prefix = [0]
    for value in nums: prefix.append(prefix[-1] + value)
    def solve(a, b):
        best_a = answer = 0
        for end_b in range(a + b, len(nums) + 1):
            best_a = max(best_a, prefix[end_b - b] - prefix[end_b - b - a])
            current_b = prefix[end_b] - prefix[end_b - b]
            answer = max(answer, best_a + current_b)
        return answer
    return max(solve(first_len, second_len), solve(second_len, first_len))

# ----------------------------------------------------------------------------
# PROBLEM 8.9: Maximum Score of a Good Subarray
# LeetCode 1793 (Hard)
# ----------------------------------------------------------------------------
"""
QUESTION:
Expand around k, greedily taking the side with the larger next value while tracking the minimum.

Example:
Input: nums = [1,4,3,7,4,5], k = 3
Output: 15
Explanation: The subarray [4,3,7,4,5] includes index 3; its minimum is 3 and its length is 5, so the score is 15.

WHY KADANE'S ALGORITHM:
- This implementation demonstrates kadane's algorithm.
- This version is included to practice and recognize the kadane's algorithm pattern.

COMPLEXITY:
- Time O(n), Space O(1)
"""

def maximum_score_good_subarray(nums, k):
    left = right = k
    minimum = answer = nums[k]
    while left > 0 or right < len(nums) - 1:
        if left == 0:
            right += 1
        elif right == len(nums) - 1:
            left -= 1
        elif nums[left - 1] > nums[right + 1]:
            left -= 1
        else:
            right += 1
        minimum = min(minimum, nums[left], nums[right])
        answer = max(answer, minimum * (right - left + 1))
    return answer

# ----------------------------------------------------------------------------
# PROBLEM 8.10: Maximum Subarray Min-Product
# LeetCode 1856 (Medium)
# ----------------------------------------------------------------------------
"""
QUESTION:
Use prefix sums plus a monotonic stack to find each value's maximal minimum range.

Example:
Input: nums = [1,2,3,2]
Output: 14
Explanation: Subarray [2,3,2] has sum 7 and minimum 2, so 7 * 2 = 14.

WHY KADANE'S ALGORITHM:
- This implementation demonstrates kadane's algorithm.
- This version is included to practice and recognize the kadane's algorithm pattern.

COMPLEXITY:
- Time O(n), Space O(n)
"""

def max_sum_min_product(nums):
    prefix = [0]
    for value in nums: prefix.append(prefix[-1] + value)
    stack = []
    answer = 0
    for i in range(len(nums) + 1):
        current = 0 if i == len(nums) else nums[i]
        while stack and nums[stack[-1]] >= current:
            index = stack.pop()
            left = stack[-1] + 1 if stack else 0
            total = prefix[i] - prefix[left]
            answer = max(answer, nums[index] * total)
        stack.append(i)
    return answer % (10**9 + 7)
