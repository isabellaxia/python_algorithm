"""
================================================================================
PROBLEM: Assign jobs (Minimum Weight Bipartite Matching / Assignment Problem)
================================================================================
Overview:
  Given n jobs and n people, assign each job i to a distinct person j such that 
  the total cost sum(C_ij) is minimized. C_ij represents the cost of assigning 
  job i to person j.

Key Constraints & Observations:
  - Small Constraint: 1 <= n <= 11.
  - Given n <= 11, the total number of permutations (assignments) is at most 
    11! = 39,916,800.
  - A Bitmask Dynamic Programming or Backtracking with Branch-and-Bound approach 
    will run almost instantaneously and well within the 1000ms time limit.

Algorithm Strategy:
  1. Dynamic Programming with Bitmask:
     - `dp[mask]`: minimum cost to assign jobs to the subset of people represented 
       by `mask` (where a set bit `k` in `mask` means person `k` has been assigned a job).
     - State transition:
       - Count set bits in `mask` to know the current job index `i = popcount(mask)`.
       - For each unassigned person `j` (where `(mask & (1 << j)) == 0`):
         `dp[mask | (1 << j)] = min(dp[mask | (1 << j)], dp[mask] + cost[i][j])`
  2. Base Case & Target:
     - Base Case: `dp[0] = 0` (0 jobs assigned, 0 cost).
     - Target State: `dp[(1 << n) - 1]` (all n jobs assigned to all n people).

Constraints:
  - 1 <= n <= 11
  - 1 <= C_ij <= 1000

Complexity:
  - Time:  O(n * 2^n) — for n = 11, 11 * 2048 = 22,528 operations.
  - Space: O(2^n) — DP table size of 2048 entries.
================================================================================
"""

def dfs(k, current_sum):
  global best
  if k == n:
    best = min(best, current_sum)
    return
  if current_sum >= best:
    return
  for j in range(n):
    if not used[j]:
      used[j] = True
      dfs(k + 1, current_sum + cost[k][j])
      used[j] = False
n = int(input())
cost = [list(map(int, input().split())) for _ in range(n)]
used = [False] * n 
best = float('inf')
dfs(0, 0)
print(best)