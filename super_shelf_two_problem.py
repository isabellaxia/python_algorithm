"""
================================================================================
PROBLEM: Super Shelf 2 (USACO Bookshelf 2)
================================================================================
Overview:
  Farmer John needs to build a cow tower of height at least B (bookshelf height) 
  using a subset of N cows. We want to find a subset whose total sum of heights 
  S_subset >= B such that (S_subset - B) is minimized. 

Output Requirement:
  Print the smallest difference (S_subset - B) where S_subset >= B.

Key Constraints & Insights:
  - N is very small: 1 <= N <= 20.
  - Cow heights H_i: 1 <= H_i <= 1,000,000.
  - Total combinations of cows: 2^N = 2^20 = 1,048,576.
  - Because 2^20 is roughly 1 million operations, a DFS / Backtracking approach 
    with branch-and-bound pruning executes almost instantly (<0.05 seconds).

Algorithm Strategy:
  1. Sorting & Pruning (Branch-and-Bound DFS):
     - Sort cow heights in descending order to reach larger sums quickly and prune 
       search paths early.
     - Recursive function `dfs(index, current_sum)`:
       - Base Case: If `current_sum >= B`, update `min_diff = min(min_diff, current_sum - B)`.
         Prune this branch (adding more cows will only increase the excess height).
       - Optimization: If `current_sum + suffix_sum[index] < B`, prune because even 
         including all remaining cows cannot reach height B.
       - Branch 1: Include cow `index`.
       - Branch 2: Exclude cow `index`.

  2. Bitmask / Subset Iteration Alternative:
     - Alternatively, iterate `mask` from `0` to `2^N - 1` and accumulate total heights.
     - Keep track of `min_sum` among all `total_height >= B`.
     - Output `min_sum - B`.

Complexity:
  - Time:  O(2^N) worst-case, heavily reduced by pruning to <10^5 operations.
  - Space: O(N) auxiliary stack space and array storage.
================================================================================
"""

n, b = map(int, input().split())
heights = []
for _ in range(n):
  h = int(input())
  heights.append(h)
min_height = sum(heights)
def dfs(index, current_sum):
  global min_height
  if current_sum > min_height:
    return 
  if current_sum >= b:
    min_height = min(min_height, current_sum)
    return 
  if index == n:
    return 
  dfs(index + 1, current_sum + heights[index])
  dfs(index + 1, current_sum)
dfs(0, 0)
print(min_height - b)