"""
================================================================================
PROBLEM: Division of numbers (Integer Partition into K parts)
================================================================================
Overview:
  Find the number of unique ways to partition an integer n into k positive 
  (nonzero) integers such that order does not matter (e.g., 1+1+5 is the same as 
  5+1+1).

Mathematical Insight:
  - This is the standard integer partition problem into exactly k parts, $P(n, k)$.
  - Recurrence Relation:
      dp[i][j] = dp[i - 1][j - 1] + dp[i - j][j]
    Explanation:
      1. Case 1 (At least one part is 1): Remove the part of size 1, leaving a 
         partition of (i - 1) into (j - 1) parts -> dp[i - 1][j - 1].
      2. Case 2 (All parts are strictly greater than 1): Subtract 1 from all j 
         parts, leaving a partition of (i - j) into j parts -> dp[i - j][j].

Algorithm Strategy:
  1. Dynamic Programming / Memoization:
     - Use a 2D DP table `dp[i][j]` representing partitions of number `i` into `j` parts.
     - Base Cases:
       - `dp[0][0] = 1`
       - `dp[i][j] = 0` if `i < j` or `j <= 0` or `i <= 0` (for j > 0).
  2. Alternative Memoized DFS:
     - `dfs(rem_sum, rem_parts, min_val)` ensures non-decreasing order to avoid 
       duplicates without order dependency.

Complexity:
  - Time:  O(n * k) — Filling an n x k DP table.
  - Space: O(n * k) — Storage for the memoization table / DP array.
================================================================================
"""

n, k = map(int, input().split())
list1 = []
count = 0
prev = 1
memo = {}
def dfs(step, sum1):
  global count, prev
  state = (len(list1), sum1, prev)
  if len(list1) == k:
    if sum1 == n:
      return 1
    return 0
  if state in memo:
      return memo[state]
  local_count = 0
  old = prev
  for i in range(prev, n - sum1 + 1):
    step = i
    prev = i
    list1.append(i)
    local_count += dfs(step + 1, sum1 + i)
    list1.pop()
  prev = old
  memo[state] = local_count
  return local_count
count = dfs(0, 0)
print(count)