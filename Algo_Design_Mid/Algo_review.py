"""
================================================================================
ALGORITHM SELECTION AND COMPARISON GUIDE
================================================================================
Purpose:
- Explain when each algorithm is most suitable.
- Compare two or three related approaches.
- Show the advantages and disadvantages of each approach.
- Help identify an algorithm from the wording and constraints of a problem.

ALGORITHMS COVERED:
1. Brute Force
2. Accumulation / Prefix Sum
3. Recursion / Exhaustive Search
4. Greedy Algorithm
5. Divide and Conquer
6. Memoization (Top-Down Dynamic Programming)
7. Dynamic Programming (Bottom-Up)
8. Kadane's Algorithm

TABLE OF CONTENTS (exact starting lines):
SECTION 1: QUICK ALGORITHM SELECTION GUIDE                        starts at line 40
SECTION 2: BRUTE FORCE VS PREFIX SUM VS KADANE                    starts at line 87
SECTION 3: RECURSION VS MEMOIZATION VS BOTTOM-UP DP               starts at line 174
SECTION 4: MINIMUM COIN CHANGE COMPARISON                         starts at line 256
SECTION 5: 0-1 KNAPSACK COMPARISON                                starts at line 325
SECTION 6: EDIT DISTANCE COMPARISON                               starts at line 390
SECTION 7: FIBONACCI COMPARISON                                   starts at line 450
SECTION 8: GREEDY VS DYNAMIC PROGRAMMING VS DIVIDE AND CONQUER    starts at line 507
SECTION 9: MEMOIZATION VS TABULATION — DETAILED DECISION          starts at line 594
SECTION 10: ALGORITHM ADVANTAGE AND DISADVANTAGE SUMMARY          starts at line 618
SECTION 11: EXAM-STYLE IDENTIFICATION QUESTIONS                   starts at line 634
SECTION 12: SMALL REFERENCE IMPLEMENTATIONS                       starts at line 669
================================================================================
"""

# This file is a study guide. The functions at the end are optional examples.

# ============================================================================
# SECTION 1: QUICK ALGORITHM SELECTION GUIDE
# ============================================================================
"""
Use these clues when choosing an algorithm:

BRUTE FORCE
- The input is small.
- You must try every pair, subarray, subset, or possibility.
- You need a simple correct solution before optimizing.

ACCUMULATION / PREFIX SUM
- Many questions ask for the sum of a range.
- You repeatedly need totals from index left to index right.
- A current answer can be updated from a previous running total.

RECURSION / EXHAUSTIVE SEARCH
- A problem can be divided into choices.
- The question asks for every combination, permutation, subset, or path.
- The input is small enough to explore a decision tree.

GREEDY
- You can make the best local choice now and never need to undo it.
- The problem has a proven greedy-choice property.
- Typical words: earliest finish, minimum number of intervals, maximum immediate gain.

DIVIDE AND CONQUER
- The problem can be divided into independent smaller parts.
- Solve the parts, then combine their answers.
- Typical examples: merge sort, binary search, maximum subarray by crossing midpoint.

MEMOIZATION
- A recursive solution repeats the same states.
- The state space is sparse, so not every possible state may be needed.
- You want recursion but need to avoid repeated work.

DYNAMIC PROGRAMMING
- The problem has overlapping subproblems and optimal substructure.
- You can define a state and recurrence relation.
- You want predictable performance without recursion-depth problems.

KADANE'S ALGORITHM
- The problem asks for the maximum or minimum sum of a contiguous subarray.
- The answer can be updated while scanning the array once.
- You need O(n) time and normally O(1) extra space.
"""

# ============================================================================
# SECTION 2: BRUTE FORCE VS PREFIX SUM VS KADANE
# ============================================================================
"""
COMMON PROBLEM TYPE:
Find information about subarrays, especially Maximum Subarray Sum.

-------------------------------------------------------------------------------
A. BRUTE FORCE
-------------------------------------------------------------------------------
MOST SUITABLE WHEN:
- The array is small.
- You need the simplest possible solution.
- You want to verify a faster algorithm.
- You must examine every candidate subarray.

HOW IT WORKS:
Try every starting index and every ending index.

ADVANTAGES:
- Very easy to understand and implement.
- Usually easy to prove correct.
- Useful as a baseline for testing.
- Does not require recognizing a special pattern.

DISADVANTAGES:
- Usually slow: O(n^2) or O(n^3).
- Repeats much of the same work.
- Often fails on large LeetCode inputs.

-------------------------------------------------------------------------------
B. PREFIX SUM / ACCUMULATION
-------------------------------------------------------------------------------
MOST SUITABLE WHEN:
- You need many range-sum queries.
- The array does not change often.
- You need the sum from index left to right quickly.

HOW IT WORKS:
prefix[i] stores the sum of elements before index i.
Range sum = prefix[right + 1] - prefix[left].

ADVANTAGES:
- O(1) time for each range-sum query after preprocessing.
- Easy to reuse for many queries.
- Reduces repeated addition.

DISADVANTAGES:
- Requires O(n) extra space in the normal form.
- Building the prefix array costs O(n).
- By itself, it still needs O(n^2) pairs to test all subarrays.
- Less convenient if array values change frequently.

-------------------------------------------------------------------------------
C. KADANE'S ALGORITHM
-------------------------------------------------------------------------------
MOST SUITABLE WHEN:
- You need the maximum sum of one contiguous subarray.
- The array can contain negative values.
- You need the fastest standard solution.

HOW IT WORKS:
At every element, choose between:
1. Start a new subarray at the current element.
2. Extend the previous subarray.

current = max(nums[i], current + nums[i])
best = max(best, current)

ADVANTAGES:
- O(n) time.
- O(1) extra space.
- Very short implementation.
- Works correctly when all values are negative if initialized properly.

DISADVANTAGES:
- Specialized mainly for contiguous maximum/minimum subarray problems.
- Does not directly answer many separate range-sum queries.
- Can be difficult to recognize at first.
- Needs extra tracking if the actual subarray indices are required.

BEST CHOICE SUMMARY:
- Small input or baseline solution: Brute Force.
- Many range-sum questions: Prefix Sum.
- One maximum contiguous subarray question: Kadane.
"""

# ============================================================================
# SECTION 3: RECURSION VS MEMOIZATION VS BOTTOM-UP DP
# ============================================================================
"""
COMMON PROBLEM TYPES:
Fibonacci, Minimum Coin Change, 0-1 Knapsack, Edit Distance, grid paths.

-------------------------------------------------------------------------------
A. PLAIN RECURSION
-------------------------------------------------------------------------------
MOST SUITABLE WHEN:
- The input is very small.
- The recurrence is the main learning goal.
- Each recursive call handles a different state with little repeated work.
- You are generating all valid answers rather than finding only one value.

ADVANTAGES:
- Closely matches the mathematical recurrence.
- Often the easiest first solution to write.
- Natural for trees, backtracking, combinations, and divide-and-conquer.

DISADVANTAGES:
- May repeat the same subproblems many times.
- Can become exponential, such as O(2^n).
- Can cause recursion-depth or stack-overflow problems.
- Function-call overhead makes it slower.

-------------------------------------------------------------------------------
B. MEMOIZATION — TOP-DOWN DP
-------------------------------------------------------------------------------
MOST SUITABLE WHEN:
- You already have a recursive solution.
- The recursive calls repeat the same states.
- Only some states may be visited.
- A top-down explanation is easier to understand.

HOW IT WORKS:
Store every computed state in a dictionary or table.
When the same state appears again, return the stored answer.

ADVANTAGES:
- Usually requires a small change to recursive code.
- Computes only states that are actually requested.
- Often easier to derive than bottom-up DP.
- Removes most repeated work.

DISADVANTAGES:
- Uses memory for both cache and recursion stack.
- Can still hit Python's recursion limit.
- Dictionary lookup may add overhead.
- State ordering is less explicit.

-------------------------------------------------------------------------------
C. BOTTOM-UP DYNAMIC PROGRAMMING
-------------------------------------------------------------------------------
MOST SUITABLE WHEN:
- The order of smaller states is clear.
- You need predictable time and memory usage.
- The input may be too large for recursion.
- Most or all states must be calculated anyway.

HOW IT WORKS:
Start from base cases and fill a table until reaching the final answer.

ADVANTAGES:
- No recursion-depth problem.
- Usually faster in practice than memoization.
- Easy to optimize space by keeping only previous rows or values.
- State-computation order is clear.

DISADVANTAGES:
- May calculate states that are never needed.
- Can be harder to design correctly.
- Table indexing and loop order can be confusing.
- Full tables may use a large amount of memory.

BEST CHOICE SUMMARY:
- Learning or tiny input: Plain Recursion.
- Recursive structure with repeated states: Memoization.
- Large input and clear state order: Bottom-Up DP.
"""

# ============================================================================
# SECTION 4: MINIMUM COIN CHANGE COMPARISON
# ============================================================================
"""
PROBLEM:
Find the minimum number of coins needed to create a target amount.

COMPARE: GREEDY VS RECURSION VS DYNAMIC PROGRAMMING

-------------------------------------------------------------------------------
A. GREEDY COIN CHANGE
-------------------------------------------------------------------------------
MOST SUITABLE WHEN:
- The coin system is known to be greedy-safe, such as many standard currencies.
- You need a very fast solution.
- A proof confirms that choosing the largest coin first is always optimal.

ADVANTAGES:
- Simple and fast.
- Often O(number of coin types) or proportional to coins selected.
- Uses very little memory.

DISADVANTAGES:
- Does not work for every coin system.
- Example: coins [1, 3, 4], amount 6.
  Greedy gives 4 + 1 + 1 = 3 coins.
  Optimal gives 3 + 3 = 2 coins.
- A locally best choice may block the globally best answer.

-------------------------------------------------------------------------------
B. RECURSIVE EXHAUSTIVE SEARCH
-------------------------------------------------------------------------------
MOST SUITABLE WHEN:
- The target amount is very small.
- You want to demonstrate all choices.
- You are deriving the recurrence before optimization.

ADVANTAGES:
- Explores every possibility, so it can find the true optimum.
- Easy to connect to the problem definition.

DISADVANTAGES:
- Extremely slow because the same amounts are solved repeatedly.
- May take exponential time.
- May cause deep recursion.

-------------------------------------------------------------------------------
C. DYNAMIC PROGRAMMING
-------------------------------------------------------------------------------
MOST SUITABLE WHEN:
- Coin denominations are arbitrary.
- You must guarantee the minimum number of coins.
- The amount is large enough that recursion is too slow.

ADVANTAGES:
- Always finds the optimum when a solution exists.
- Typical time: O(amount × number_of_coins).
- Can be written with one one-dimensional array.

DISADVANTAGES:
- Uses O(amount) memory.
- May be expensive when the amount is extremely large.
- Requires careful initialization with infinity.

BEST CHOICE:
- Use Greedy only when correctness is guaranteed for the coin system.
- Otherwise use Memoization or Bottom-Up DP.
"""

# ============================================================================
# SECTION 5: 0-1 KNAPSACK COMPARISON
# ============================================================================
"""
PROBLEM:
Each item may be selected once or not selected. Maximize value without exceeding capacity.

COMPARE: RECURSIVE BRUTE FORCE VS MEMOIZATION VS BOTTOM-UP DP

-------------------------------------------------------------------------------
A. RECURSIVE BRUTE FORCE
-------------------------------------------------------------------------------
MOST SUITABLE WHEN:
- There are very few items.
- You need to clearly show the two choices: take or skip.

ADVANTAGES:
- Closely matches the decision tree.
- Easy to prove: every item is either included or excluded.

DISADVANTAGES:
- O(2^n) time in the worst case.
- Repeats states with the same item index and capacity.
- Not practical for many items.

-------------------------------------------------------------------------------
B. MEMOIZATION
-------------------------------------------------------------------------------
MOST SUITABLE WHEN:
- The recursive take/skip structure is easy to understand.
- Some item-capacity states may never be reached.

ADVANTAGES:
- Reduces time to roughly O(n × capacity).
- Preserves the simple recursive structure.
- Can use a dictionary for sparse states.

DISADVANTAGES:
- Uses recursion stack plus cache.
- Dictionary-based states can have overhead.
- Capacity must normally be an integer state.

-------------------------------------------------------------------------------
C. BOTTOM-UP DP
-------------------------------------------------------------------------------
MOST SUITABLE WHEN:
- You need reliable performance for many items.
- You want to reconstruct or inspect the full table.
- You need to avoid recursion.

ADVANTAGES:
- O(n × capacity) time.
- No recursion limit.
- Can be reduced from O(n × capacity) space to O(capacity).

DISADVANTAGES:
- Pseudo-polynomial: large capacity makes it expensive.
- One-dimensional optimization requires iterating capacity backward.
- Iterating forward accidentally changes it into unbounded knapsack.

IMPORTANT LOOP RULE:
For 0-1 Knapsack with a one-dimensional DP array:
- Loop capacity backward so each item is used at most once.
"""

# ============================================================================
# SECTION 6: EDIT DISTANCE COMPARISON
# ============================================================================
"""
PROBLEM:
Find the minimum insertions, deletions, and replacements needed to change one string into another.

COMPARE: RECURSION VS MEMOIZATION VS BOTTOM-UP DP

-------------------------------------------------------------------------------
A. RECURSION
-------------------------------------------------------------------------------
MOST SUITABLE WHEN:
- Strings are tiny.
- You are learning the three choices: insert, delete, replace.

ADVANTAGES:
- Clearly expresses the recurrence.
- Easy to understand conceptually.

DISADVANTAGES:
- Repeats the same suffix or prefix states.
- Exponential time in the naive form.
- Quickly becomes unusable.

-------------------------------------------------------------------------------
B. MEMOIZATION
-------------------------------------------------------------------------------
MOST SUITABLE WHEN:
- You prefer solving from the full strings toward base cases.
- Some states may not need to be visited.

ADVANTAGES:
- O(m × n) states.
- Easy conversion from recursion.
- Good for explaining the meaning of state (i, j).

DISADVANTAGES:
- Uses cache plus recursion stack.
- May encounter recursion-depth limitations for long strings.

-------------------------------------------------------------------------------
C. BOTTOM-UP DP
-------------------------------------------------------------------------------
MOST SUITABLE WHEN:
- Strings may be long.
- You want predictable O(m × n) performance.
- You need to reconstruct the actual edit operations.

ADVANTAGES:
- No recursive overhead.
- Full table makes reconstruction possible.
- Space can be optimized to O(min(m, n)) when only distance is needed.

DISADVANTAGES:
- Full table uses O(m × n) memory.
- Initialization of the first row and column must be correct.
- More indexing details than the recursive version.
"""

# ============================================================================
# SECTION 7: FIBONACCI COMPARISON
# ============================================================================
"""
COMPARE: NAIVE RECURSION VS MEMOIZATION VS ITERATIVE DP

-------------------------------------------------------------------------------
A. NAIVE RECURSION
-------------------------------------------------------------------------------
MOST SUITABLE WHEN:
- n is very small.
- The purpose is to teach recursion.

ADVANTAGES:
- Very short and matches F(n) = F(n-1) + F(n-2).

DISADVANTAGES:
- Exponential time, approximately O(2^n).
- Recalculates the same values many times.
- Uses recursion-stack memory.

-------------------------------------------------------------------------------
B. MEMOIZATION
-------------------------------------------------------------------------------
MOST SUITABLE WHEN:
- You want to keep the recursive formula.
- You want a direct example of top-down DP.

ADVANTAGES:
- O(n) time.
- Easy improvement over naive recursion.

DISADVANTAGES:
- O(n) cache and O(n) recursion stack.
- Slower than a simple loop because of function calls.

-------------------------------------------------------------------------------
C. ITERATIVE BOTTOM-UP DP
-------------------------------------------------------------------------------
MOST SUITABLE WHEN:
- You only need Fibonacci numbers up to n.
- n may be large.
- You want the most practical simple solution.

ADVANTAGES:
- O(n) time and O(1) extra space.
- No recursion limit.
- Very efficient in practice.

DISADVANTAGES:
- Does not demonstrate the recursive structure as directly.
- Still performs n iterations; matrix exponentiation is faster for enormous n.

BEST CHOICE:
For normal programming tasks, use iterative bottom-up Fibonacci.
"""

# ============================================================================
# SECTION 8: GREEDY VS DYNAMIC PROGRAMMING VS DIVIDE AND CONQUER
# ============================================================================
"""
These techniques are often confused because all of them break a difficult problem into simpler decisions.

-------------------------------------------------------------------------------
A. GREEDY
-------------------------------------------------------------------------------
DECISION STYLE:
Choose the best option now and never reconsider it.

USE WHEN:
- A proof shows local optimal choices create a global optimum.
- Subproblems do not need many alternative histories.

ADVANTAGES:
- Usually the fastest and simplest approach.
- Often O(n) or O(n log n).
- Low memory usage.

DISADVANTAGES:
- Can give a wrong answer without the greedy-choice property.
- Correctness proof may be difficult.

EXAMPLES:
- Activity selection.
- Jump Game.
- Interval scheduling.
- Some coin systems.

-------------------------------------------------------------------------------
B. DYNAMIC PROGRAMMING
-------------------------------------------------------------------------------
DECISION STYLE:
Evaluate and store results for many states before selecting the best answer.

USE WHEN:
- Choices affect future possibilities.
- The same subproblems repeat.
- You need a guaranteed optimal result.

ADVANTAGES:
- More generally reliable than greedy.
- Guarantees optimum when recurrence and states are correct.

DISADVANTAGES:
- Usually uses more time and memory than greedy.
- State design can be difficult.

EXAMPLES:
- 0-1 Knapsack.
- Edit Distance.
- General Minimum Coin Change.

-------------------------------------------------------------------------------
C. DIVIDE AND CONQUER
-------------------------------------------------------------------------------
DECISION STYLE:
Divide input into mostly independent parts, solve each part, and combine results.

USE WHEN:
- Subproblems are independent or have little overlap.
- The input naturally splits into halves or sections.

ADVANTAGES:
- Often produces efficient O(n log n) algorithms.
- Natural for parallel processing.
- Clean recursive structure.

DISADVANTAGES:
- Recursive calls add stack overhead.
- Combining results may be difficult.
- If subproblems overlap heavily, DP is usually better.

EXAMPLES:
- Merge Sort.
- Quick Sort.
- Binary Search.
- Maximum Subarray using a crossing-midpoint calculation.

MEMORY RULE:
- Independent subproblems -> Divide and Conquer.
- Repeated overlapping subproblems -> Dynamic Programming.
- Safe permanent local choice -> Greedy.
"""

# ============================================================================
# SECTION 9: MEMOIZATION VS TABULATION — DETAILED DECISION
# ============================================================================
"""
Choose MEMOIZATION when:
- The recurrence is naturally recursive.
- Only a small portion of the entire state table is reachable.
- You want simpler code first.
- Recursion depth is safe.

Choose TABULATION when:
- Most states are needed.
- You know the correct dependency order.
- Performance and low overhead matter.
- Recursion depth could be too large.
- You want to optimize memory using rolling rows or a 1D array.

Example:
For Edit Distance with strings of lengths m and n:
- Memoization may skip some states if many characters match.
- Tabulation normally fills all m × n states.
- Both have O(m × n) worst-case time.
"""

# ============================================================================
# SECTION 10: ALGORITHM ADVANTAGE AND DISADVANTAGE SUMMARY
# ============================================================================
"""
ALGORITHM                 MAIN ADVANTAGE                  MAIN DISADVANTAGE
-------------------------------------------------------------------------------
Brute Force               Simple and reliable            Usually very slow
Prefix Sum                Fast range-sum queries          Extra preprocessing/storage
Recursion                  Natural problem expression     Stack and repeated work
Greedy                     Fast and memory-efficient      Not always optimal
Divide and Conquer         Efficient independent splitting Combining may be complex
Memoization                Avoids repeated recursive work Recursion and cache overhead
Bottom-Up DP               Predictable and optimizable    State/table design is harder
Kadane                     O(n), O(1) for max subarray     Specialized use case
"""

# ============================================================================
# SECTION 11: EXAM-STYLE IDENTIFICATION QUESTIONS
# ============================================================================
"""
1. "Try every possible pair."
   Answer: Brute Force.

2. "Answer 100,000 sum queries on a fixed array."
   Answer: Prefix Sum.

3. "Generate every subset of a set."
   Answer: Recursion / Backtracking / Exhaustive Search.

4. "Choose the interval that finishes earliest."
   Answer: Greedy, when the standard activity-selection conditions apply.

5. "Split the array into two halves, solve both, and combine."
   Answer: Divide and Conquer.

6. "The recursive solution repeatedly calculates state (i, j)."
   Answer: Memoization or Dynamic Programming.

7. "The input is large and recursion may exceed Python's limit."
   Answer: Bottom-Up Dynamic Programming.

8. "Find the maximum sum of one contiguous subarray."
   Answer: Kadane's Algorithm.

9. "Each item can be used only once and capacity is limited."
   Answer: 0-1 Knapsack DP; in 1D DP, loop capacity backward.

10. "Use the fewest arbitrary coins to make an amount."
    Answer: Dynamic Programming, unless the coin system is proven greedy-safe.
"""

# ============================================================================
# SECTION 12: SMALL REFERENCE IMPLEMENTATIONS
# ============================================================================

def maximum_subarray_bruteforce(nums):
    """O(n^2) baseline solution."""
    best = nums[0]
    for start in range(len(nums)):
        total = 0
        for end in range(start, len(nums)):
            total += nums[end]
            best = max(best, total)
    return best


def build_prefix_sum(nums):
    """Build prefix array where prefix[i] is sum(nums[:i])."""
    prefix = [0]
    for value in nums:
        prefix.append(prefix[-1] + value)
    return prefix


def range_sum(prefix, left, right):
    """Return inclusive range sum nums[left:right+1]."""
    return prefix[right + 1] - prefix[left]


def kadane(nums):
    """O(n) maximum contiguous subarray sum."""
    current = best = nums[0]
    for value in nums[1:]:
        current = max(value, current + value)
        best = max(best, current)
    return best


def fibonacci_memoized(n, memo=None):
    """Top-down dynamic programming."""
    if memo is None:
        memo = {0: 0, 1: 1}
    if n not in memo:
        memo[n] = fibonacci_memoized(n - 1, memo) + fibonacci_memoized(n - 2, memo)
    return memo[n]


def fibonacci_bottom_up(n):
    """Bottom-up DP with O(1) extra space."""
    if n <= 1:
        return n
    previous, current = 0, 1
    for _ in range(2, n + 1):
        previous, current = current, previous + current
    return current


def minimum_coin_change_dp(coins, amount):
    """Correct for arbitrary positive coin denominations."""
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    for current_amount in range(1, amount + 1):
        for coin in coins:
            if coin <= current_amount:
                dp[current_amount] = min(
                    dp[current_amount],
                    1 + dp[current_amount - coin]
                )
    return -1 if dp[amount] == float("inf") else dp[amount]


def knapsack_01_optimized(weights, values, capacity):
    """One-dimensional 0-1 Knapsack DP. Capacity loops backward."""
    dp = [0] * (capacity + 1)
    for weight, value in zip(weights, values):
        for current_capacity in range(capacity, weight - 1, -1):
            dp[current_capacity] = max(
                dp[current_capacity],
                value + dp[current_capacity - weight]
            )
    return dp[capacity]


if __name__ == "__main__":
    sample = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    print("Brute Force Maximum Subarray:", maximum_subarray_bruteforce(sample))
    print("Kadane Maximum Subarray:", kadane(sample))
    print("Fibonacci(10):", fibonacci_bottom_up(10))
    print("Minimum coins for 6 using [1, 3, 4]:", minimum_coin_change_dp([1, 3, 4], 6))
