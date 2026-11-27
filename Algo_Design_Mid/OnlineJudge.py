# ============================================================================
# TIMUS ONLINE JUDGE — VOLUME 3 ALGORITHM DESIGN STUDY FILE
# Problems 1200–1299
# ============================================================================
"""
This file follows the same study format as algorithms_example.py:

- Problem statement summary
- Example
- Why the algorithm is used
- Time and space complexity
- Reusable Python function
- Test cases
- Final algorithm selection guide
- Quick problem index

IMPORTANT:
This is a STUDY FILE containing many problems in one Python program.
For Timus submission, copy only the solution for the required problem or
use the separate submission-ready files provided in the ZIP package.
"""

from typing import List, Tuple


# ============================================================================
# SECTION 1: GREEDY ALGORITHM
# ============================================================================

# ----------------------------------------------------------------------------
# PROBLEM 1.1: Timus 1203 — Scientific Conference
# ----------------------------------------------------------------------------
"""
QUESTION:
A scientist wants to attend the maximum possible number of reports.
Each report has a starting time and an ending time. Reports cannot overlap.

Example:
Input reports: [(1, 5), (2, 3), (4, 6)]
Output: 2
Explanation: Attend reports (2, 3) and (4, 6).

WHY GREEDY:
- Choosing the report that finishes earliest leaves the most time for later.
- Sorting by ending time gives the optimal answer.
- This is the classic interval scheduling problem.

TIME COMPLEXITY: O(n log n)
SPACE COMPLEXITY: O(n)
"""


def scientificConference(reports: List[Tuple[int, int]]) -> int:
    """Return the maximum number of non-overlapping reports."""
    reports = sorted(reports, key=lambda report: report[1])

    attended = 0
    last_end = -1

    for start, end in reports:
        # Timus requires the next report to begin after the previous one ends.
        if start > last_end:
            attended += 1
            last_end = end

    return attended


print("Problem 1.1: Timus 1203 — Scientific Conference")
print(scientificConference([(1, 5), (2, 3), (4, 6)]))  # Output: 2
print(scientificConference([(1, 2), (3, 4), (5, 6)]))  # Output: 3
print()


# ============================================================================
# SECTION 2: GRID AND PREFIX-SUM ALGORITHMS
# ============================================================================

# ----------------------------------------------------------------------------
# PROBLEM 2.1: Timus 1221 — Malevich Strikes Back!
# ----------------------------------------------------------------------------
"""
QUESTION:
Find the largest valid odd-sized black square containing the required white
diamond pattern.

WHY PREFIX SUMS:
- Many vertical ranges must be checked repeatedly.
- A column prefix sum allows the number of black cells in a vertical segment
  to be found in O(1).
- The algorithm tests possible odd square sizes from largest to smallest.

TIME COMPLEXITY: Approximately O(n^4) in this clear study implementation
SPACE COMPLEXITY: O(n^2)

NOTE:
This Timus problem has a strict time limit. This version is written mainly
for understanding the pattern-checking idea.
"""


def malevichLargestSquare(grid: List[List[int]]) -> int:
    """Return the largest valid odd square size, or 0 when none exists."""
    n = len(grid)
    if n == 0:
        return 0

    prefix = [[0] * (n + 1) for _ in range(n)]

    for col in range(n):
        total = 0
        for row in range(n):
            total += grid[row][col]
            prefix[col][row + 1] = total

    def blackCount(col: int, top: int, bottom: int) -> int:
        if top > bottom:
            return 0
        return prefix[col][bottom + 1] - prefix[col][top]

    largest = n if n % 2 == 1 else n - 1

    for size in range(largest, 2, -2):
        radius = size // 2

        for center_row in range(radius, n - radius):
            top = center_row - radius
            bottom = center_row + radius

            for center_col in range(radius, n - radius):
                valid = True

                for col in range(center_col - radius, center_col + radius + 1):
                    distance = abs(col - center_col)
                    white_top = top + distance
                    white_bottom = bottom - distance

                    # The diamond section must be white.
                    if blackCount(col, white_top, white_bottom) != 0:
                        valid = False
                        break

                    upper_size = white_top - top
                    lower_size = bottom - white_bottom

                    # The parts outside the diamond must be black.
                    if blackCount(col, top, white_top - 1) != upper_size:
                        valid = False
                        break

                    if blackCount(col, white_bottom + 1, bottom) != lower_size:
                        valid = False
                        break

                if valid:
                    return size

    return 0


print("Problem 2.1: Timus 1221 — Malevich Strikes Back!")
malevich_example = [
    [1, 1, 0, 1, 1],
    [1, 0, 0, 0, 1],
    [0, 0, 0, 0, 0],
    [1, 0, 0, 0, 1],
    [1, 1, 0, 1, 1],
]
print(malevichLargestSquare(malevich_example))  # Pattern-dependent example
print()


# ============================================================================
# SECTION 3: DYNAMIC PROGRAMMING
# ============================================================================

# ----------------------------------------------------------------------------
# PROBLEM 3.1: Timus 1223 — Chernobyl' Eagle on a Roof
# ----------------------------------------------------------------------------
"""
QUESTION:
Find the minimum number of drops required to determine the critical floor,
given a number of eggs and floors.

WHY DP:
- Each drop has two possible results:
  1. Egg breaks: use one fewer egg below.
  2. Egg survives: continue above with the same number of eggs.
- dp[e] stores how many floors can be tested using e eggs after a certain
  number of drops.

TRANSITION:
dp[e] = old_dp[e] + old_dp[e - 1] + 1

TIME COMPLEXITY: O(answer × eggs)
SPACE COMPLEXITY: O(eggs)
"""


def minimumEggDrops(eggs: int, floors: int) -> int:
    """Return the minimum worst-case number of egg drops."""
    if floors <= 0:
        return 0

    eggs = min(eggs, 64)
    reachable = [0] * (eggs + 1)
    drops = 0

    while reachable[eggs] < floors:
        drops += 1

        for egg in range(eggs, 0, -1):
            reachable[egg] = reachable[egg] + reachable[egg - 1] + 1

    return drops


print("Problem 3.1: Timus 1223 — Chernobyl' Eagle on a Roof")
print(minimumEggDrops(1, 10))   # Output: 10
print(minimumEggDrops(2, 100))  # Output: 14
print()


# ----------------------------------------------------------------------------
# PROBLEM 3.2: Timus 1225 — Flags
# ----------------------------------------------------------------------------
"""
QUESTION:
Count the number of valid flags of length n under the problem's color rules.

WHY DP:
- The answer for length n depends on the previous two lengths.
- This creates a Fibonacci-style recurrence.

STATE:
dp[i] = number of valid flags of length i

RECURRENCE:
dp[i] = dp[i - 1] + dp[i - 2]

BASE CASES:
dp[1] = 2
dp[2] = 2

TIME COMPLEXITY: O(n)
SPACE COMPLEXITY: O(1)
"""


def countFlags(n: int) -> int:
    """Return the number of valid flags."""
    if n <= 2:
        return 2

    previous_two = 2
    previous_one = 2

    for _ in range(3, n + 1):
        current = previous_one + previous_two
        previous_two, previous_one = previous_one, current

    return previous_one


print("Problem 3.2: Timus 1225 — Flags")
print(countFlags(1))  # Output: 2
print(countFlags(3))  # Output: 4
print(countFlags(5))  # Output: 10
print()


# ----------------------------------------------------------------------------
# PROBLEM 3.3: Timus 1238 — Folding
# ----------------------------------------------------------------------------
"""
QUESTION:
Compress a string into its shortest form.

A repeated substring may be represented as:
number(encoded_substring)

Example:
Input: AAAAAA
Possible output: 6(A)

WHY INTERVAL DP:
- Every substring may be split into two smaller substrings.
- A substring may also be made of repeated copies of a shorter pattern.
- The shortest encoding of a large substring depends on shortest encodings
  of smaller substrings.

STATE:
dp[left][right] = shortest encoding of text[left:right + 1]

TIME COMPLEXITY: O(n^4) in this straightforward version
SPACE COMPLEXITY: O(n^2)
"""


def shortestFolding(text: str) -> str:
    """Return a shortest encoded representation of the string."""
    n = len(text)

    if n == 0:
        return ""

    dp = [[""] * n for _ in range(n)]

    for i, character in enumerate(text):
        dp[i][i] = character

    for length in range(2, n + 1):
        for left in range(n - length + 1):
            right = left + length - 1
            best = text[left:right + 1]

            # Option 1: split into two parts.
            for middle in range(left, right):
                candidate = dp[left][middle] + dp[middle + 1][right]

                if len(candidate) < len(best):
                    best = candidate

            substring = text[left:right + 1]

            # Option 2: compress repeated copies of a shorter pattern.
            for pattern_length in range(1, length):
                if length % pattern_length != 0:
                    continue

                pattern = substring[:pattern_length]
                repetitions = length // pattern_length

                if pattern * repetitions == substring:
                    encoded_pattern = dp[left][left + pattern_length - 1]
                    candidate = f"{repetitions}({encoded_pattern})"

                    if len(candidate) < len(best):
                        best = candidate

            dp[left][right] = best

    return dp[0][n - 1]


print("Problem 3.3: Timus 1238 — Folding")
print(shortestFolding("AAAAAA"))      # Expected compact form: 6(A)
print(shortestFolding("ABCABCABC"))   # Expected compact form: 3(ABC)
print()


# ----------------------------------------------------------------------------
# PROBLEM 3.4: Timus 1244 — Gentlemen
# ----------------------------------------------------------------------------
"""
QUESTION:
Determine which cards are missing from an incomplete pack.

The missing cards must have total weight:
sum(all card weights) - incomplete pack weight

Output meanings:
- No possible subset: 0
- More than one possible subset: -1
- Exactly one subset: print its card numbers

WHY 0-1 KNAPSACK / SUBSET-SUM DP:
- Each card may be selected at most once.
- We need to know whether a target sum is impossible, unique, or ambiguous.
- Iterating backward prevents using the same card more than once.

TIME COMPLEXITY: O(n × target)
SPACE COMPLEXITY: O(target)
"""


def findMissingCards(incomplete_weight: int, weights: List[int]):
    """
    Return:
    []   when no solution exists,
    None when multiple solutions exist,
    list of 1-based card numbers when the solution is unique.
    """
    target = sum(weights) - incomplete_weight

    if target < 0:
        return []

    solution_count = [0] * (target + 1)
    parent_sum = [-1] * (target + 1)
    parent_card = [-1] * (target + 1)
    solution_count[0] = 1

    for card_number, weight in enumerate(weights, start=1):
        for current_sum in range(target, weight - 1, -1):
            previous_sum = current_sum - weight

            if solution_count[previous_sum] == 0:
                continue

            old_count = solution_count[current_sum]
            added_count = solution_count[previous_sum]

            if old_count == 0:
                parent_sum[current_sum] = previous_sum
                parent_card[current_sum] = card_number

            solution_count[current_sum] = min(2, old_count + added_count)

    if solution_count[target] == 0:
        return []

    if solution_count[target] >= 2:
        return None

    answer = []
    current_sum = target

    while current_sum > 0:
        card_number = parent_card[current_sum]
        answer.append(card_number)
        current_sum = parent_sum[current_sum]

    return sorted(answer)


print("Problem 3.4: Timus 1244 — Gentlemen")
print(findMissingCards(6, [1, 2, 3, 4]))  # Missing total = 4; may be ambiguous
print(findMissingCards(7, [1, 2, 4]))     # Missing total = 0; unique empty set
print()


# ----------------------------------------------------------------------------
# PROBLEM 3.5: Timus 1260 — Nudnik Photographer
# ----------------------------------------------------------------------------
"""
QUESTION:
Count the number of valid photographer arrangements.

WHY DP:
- The number of arrangements for n can be built from smaller values.
- The recurrence is supplied by the structure of valid arrangements.

BASE CASES:
dp[1] = 1
dp[2] = 1
dp[3] = 2

RECURRENCE:
dp[n] = dp[n - 1] + dp[n - 3] + 1

TIME COMPLEXITY: O(n)
SPACE COMPLEXITY: O(n)
"""


def nudnikPhotographer(n: int) -> int:
    """Return the number of valid arrangements."""
    if n <= 2:
        return 1

    dp = [0] * (n + 1)
    dp[1] = 1
    dp[2] = 1
    dp[3] = 2

    for size in range(4, n + 1):
        dp[size] = dp[size - 1] + dp[size - 3] + 1

    return dp[n]


print("Problem 3.5: Timus 1260 — Nudnik Photographer")
print(nudnikPhotographer(3))  # Output: 2
print(nudnikPhotographer(4))  # Output: 4
print(nudnikPhotographer(5))  # Output: 6
print()


# ----------------------------------------------------------------------------
# PROBLEM 3.6: Timus 1287 — Mars Canals
# ----------------------------------------------------------------------------
"""
QUESTION:
Find the longest continuous line of equal cells in the grid.

Directions checked:
- Horizontal
- Vertical
- Diagonal down-right
- Diagonal down-left

WHY GRID DP:
- The longest line ending at a cell depends on the previous cell in the same
  direction.
- Four DP tables record the line length ending at each position.

TIME COMPLEXITY: O(n^2)
SPACE COMPLEXITY: O(n^2)
"""


def longestMarsCanal(grid: List[List[str]]) -> int:
    """Return the longest equal-cell line in four directions."""
    n = len(grid)

    if n == 0:
        return 0

    horizontal = [[1] * n for _ in range(n)]
    vertical = [[1] * n for _ in range(n)]
    diagonal_right = [[1] * n for _ in range(n)]
    diagonal_left = [[1] * n for _ in range(n)]

    answer = 1

    for row in range(n):
        for col in range(n):
            if col > 0 and grid[row][col] == grid[row][col - 1]:
                horizontal[row][col] = horizontal[row][col - 1] + 1

            if row > 0 and grid[row][col] == grid[row - 1][col]:
                vertical[row][col] = vertical[row - 1][col] + 1

            if row > 0 and col > 0 and grid[row][col] == grid[row - 1][col - 1]:
                diagonal_right[row][col] = diagonal_right[row - 1][col - 1] + 1

            if (
                row > 0
                and col + 1 < n
                and grid[row][col] == grid[row - 1][col + 1]
            ):
                diagonal_left[row][col] = diagonal_left[row - 1][col + 1] + 1

            answer = max(
                answer,
                horizontal[row][col],
                vertical[row][col],
                diagonal_right[row][col],
                diagonal_left[row][col],
            )

    return answer


print("Problem 3.6: Timus 1287 — Mars Canals")
mars_grid = [
    ["A", "B", "C", "D"],
    ["E", "A", "F", "G"],
    ["H", "I", "A", "J"],
    ["K", "L", "M", "A"],
]
print(longestMarsCanal(mars_grid))  # Output: 4
print()


# ============================================================================
# SECTION 4: KADANE'S ALGORITHM
# ============================================================================

# ----------------------------------------------------------------------------
# PROBLEM 4.1: Timus 1296 — Hyperjump
# ----------------------------------------------------------------------------
"""
QUESTION:
Find the maximum sum of a continuous part of the sequence.

The empty alpha phase is allowed, so if all values are negative, the answer
is zero.

Example:
Input values: [-2, 3, 5, -1, 4, -10]
Output: 11
Explanation: Best continuous segment is [3, 5, -1, 4].

WHY KADANE'S ALGORITHM:
- At each position, decide whether to:
  1. Continue the current segment, or
  2. Discard it and use the empty segment with sum zero.
- Only the current best ending sum and global best are required.

DP IDEA:
current = max(0, current + value)
answer = max(answer, current)

TIME COMPLEXITY: O(n)
SPACE COMPLEXITY: O(1)
"""


def hyperjump(values: List[int]) -> int:
    """Return the maximum contiguous segment sum, allowing an empty segment."""
    current = 0
    answer = 0

    for value in values:
        current = max(0, current + value)
        answer = max(answer, current)

    return answer


print("Problem 4.1: Timus 1296 — Hyperjump")
print(hyperjump([-2, 3, 5, -1, 4, -10]))  # Output: 11
print(hyperjump([-5, -2, -8]))             # Output: 0
print()


# ============================================================================
# ALGORITHM DESIGN SUMMARY
# ============================================================================

print("=" * 80)
print("TIMUS VOLUME 3 — ALGORITHM DESIGN SUMMARY")
print("=" * 80)
print("""
ALGORITHM SELECTION GUIDE:
==========================

1. GREEDY INTERVAL SCHEDULING
   - Choose the maximum number of non-overlapping intervals
   - Sort by finishing time
   - Timus example: 1203 Scientific Conference

2. PREFIX SUMS
   - Repeatedly count values inside ranges
   - Precompute cumulative totals for O(1) range queries
   - Timus example: 1221 Malevich Strikes Back!

3. DYNAMIC PROGRAMMING
   - A large answer depends on smaller repeated subproblems
   - Look for: count ways, minimum attempts, shortest encoding, subset sum
   - Timus examples: 1223, 1225, 1238, 1244, 1260, 1287

4. 0-1 KNAPSACK / SUBSET SUM
   - Each item can be selected once
   - Traverse sums backward to prevent item reuse
   - Timus example: 1244 Gentlemen

5. INTERVAL DP
   - State represents a substring or interval
   - Try splitting the interval at every possible position
   - Timus example: 1238 Folding

6. GRID DP
   - State represents the best result ending at a grid cell
   - Use neighboring cells to update the current state
   - Timus example: 1287 Mars Canals

7. KADANE'S ALGORITHM
   - Maximum sum of a contiguous subarray
   - Keep only the best sum ending at the current position
   - Timus example: 1296 Hyperjump


TIME COMPLEXITY CHEAT SHEET:
============================

Problem | Algorithm                     | Time
--------|-------------------------------|----------------
1203    | Greedy interval scheduling    | O(n log n)
1221    | Prefix sums + pattern search  | About O(n^4)
1223    | Egg-dropping DP               | O(answer × eggs)
1225    | Fibonacci-style DP            | O(n)
1238    | Interval/string DP            | O(n^4)
1244    | 0-1 subset-sum DP             | O(n × target)
1260    | Counting DP                   | O(n)
1287    | Grid DP                       | O(n^2)
1296    | Kadane's algorithm            | O(n)


COMMON QUESTION PATTERNS:
=========================

1. "Maximum non-overlapping activities" -> Greedy
2. "Many range-sum checks"              -> Prefix sums
3. "Minimum number of attempts"         -> Dynamic programming
4. "Count the number of ways"           -> Dynamic programming
5. "Shortest encoded string"            -> Interval DP
6. "Select items once for a target sum" -> 0-1 knapsack
7. "Longest line in a grid"             -> Grid DP
8. "Maximum contiguous sum"             -> Kadane's algorithm
""")
print("=" * 80)


# ============================================================================
# PROBLEM INDEX — QUICK REFERENCE
# ============================================================================
"""
================================================================================
                         TIMUS VOLUME 3 PROBLEM INDEX
================================================================================

SECTION 1: GREEDY
-----------------
Problem 1.1 | Timus 1203 — Scientific Conference

SECTION 2: GRID AND PREFIX SUMS
-------------------------------
Problem 2.1 | Timus 1221 — Malevich Strikes Back!

SECTION 3: DYNAMIC PROGRAMMING
------------------------------
Problem 3.1 | Timus 1223 — Chernobyl' Eagle on a Roof
Problem 3.2 | Timus 1225 — Flags
Problem 3.3 | Timus 1238 — Folding
Problem 3.4 | Timus 1244 — Gentlemen
Problem 3.5 | Timus 1260 — Nudnik Photographer
Problem 3.6 | Timus 1287 — Mars Canals

SECTION 4: KADANE'S ALGORITHM
-----------------------------
Problem 4.1 | Timus 1296 — Hyperjump

================================================================================
TOTAL: 9 STUDY PROBLEMS
================================================================================

HOW TO USE:
-----------
1. Use Ctrl/Cmd + F to search for a Timus problem number.
2. Read QUESTION, WHY, STATE, and COMPLEXITY.
3. Run the included test cases.
4. For Timus submission, copy only the required solution into a separate file.
================================================================================
"""
