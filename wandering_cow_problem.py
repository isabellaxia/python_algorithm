"""
================================================================================
PROBLEM: Wandering Cow (USACO Cow Travelling)
================================================================================
Overview:
  Given an N x M grid of grassland (where '.' is walkable and '*' represents a tree/obstacle),
  a cow starts at position (R1, C1) and needs to reach (R2, C2) after EXACTLY T steps.
  In each step, the cow can move to any of its 4 orthogonal valid neighbors (up, down, left, right).
  Find the total number of distinct valid paths of length T from start to end.

Key Constraints & Insights:
  - Grid Size: 2 <= N, M <= 100
  - Time/Steps: 0 < T <= 15
  - Parity Check Optimization:
    The Manhattan distance d = |R1 - R2| + |C1 - C2| must satisfy:
    1. d <= T
    2. (T - d) % 2 == 0
    If either condition fails, the number of valid paths is 0.
  - Small T Bound (T <= 15):
    Because T is at most 15, dynamic programming over time steps (or BFS/DFS with memoization)
    runs extremely fast.

Algorithm Strategy:
  1. Dynamic Programming (2D DP table updated step-by-step):
     - `dp[r][c]`: number of ways to reach cell (r, c) at time t.
     - Base Case (t = 0):
       `dp[R1][C1] = 1`, all other `dp[r][c] = 0`.
     - Transitions for t = 1 to T:
       `next_dp[r][c] = sum(dp[nr][nc])` for all valid orthogonal neighbors (nr, nc) of (r, c).
  2. Alternative (Depth-First Search / Backtracking):
     - Since T <= 15, a simple DFS with pruning or memoization `dfs(r, c, remaining_steps)` 
       works efficiently as well.

Complexity:
  - Time:  O(T * N * M) — for N, M <= 100 and T <= 15, total operations <= 150,000.
  - Space: O(N * M) — to store the 2D DP grids.
================================================================================
"""

n, m, t = map(int, input().split())
grassland = [list(map(str, input().strip())) for _ in range(n)]
r1, c1, r2, c2 = map(int, input().split())
r1, c1, r2, c2 = r1 - 1, c1 - 1, r2 - 1, c2 - 1
memo = {}
def dfs(row, col, time_left):
  if not (0 <= col < m and 0 <= row < n) or grassland[row][col] == '*':
    return 0
  if time_left == 0:
    return 1 if (row == r2 and col == c2) else 0
  state = (row, col, time_left)
  if state in memo:
    return memo[state]
  total_paths = 0
  directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
  for dr, dc in directions:
    total_paths += dfs(row + dr, col + dc, time_left - 1)
  memo[state] = total_paths
  return total_paths
print(dfs(r1, c1, t))