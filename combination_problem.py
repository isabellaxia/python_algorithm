"""
================================================================================
PROBLEM: Combination
================================================================================
Overview:
  Given two integers n and r (1 < r < n <= 20), select r distinct numbers from 
  the set {1, 2, ..., n} and output all possible combinations in lexicographical 
  (ascending) order.

Key Requirements:
  - Combination Selection: Order does not matter, so numbers within each 
    combination must strictly increase to avoid duplicates.
  - Lexicographical Output: Process elements in ascending numerical order.
  - Formatting: Print each combination on a new line, space-separated.

Algorithm Strategy:
  1. Recursive Backtracking / Depth-First Search (DFS):
     - Pass the current path and the `start_index` (the next minimum available 
       number to pick).
  2. Recursive Step:
     - For `i` from `start_index` to `n`:
       - Append `i` to the current combination path.
       - Recurse with updated `start_index = i + 1`.
       - Backtrack by removing `i` from the path.
  3. Base Case & Pruning:
     - Base Case: When path length equals `r`, print the combination.
     - Pruning: Stop iterating if the remaining available numbers `(n - i + 1)` 
       are fewer than the remaining numbers needed `(r - len(path))`.

Constraints:
  - 1 < r < n <= 20
  - Maximum combinations: C(20, 10) = 184,756 (Executes in under 100ms).

Complexity:
  - Time:  O(r * C(n, r)) — Generates C(n, r) combinations, each taking O(r) time to print.
  - Space: O(r) — Maximum depth of the recursion stack is r.
================================================================================
"""

n, r = map(int, input().split())
combination = []
def dfs(index, previous):
  if index == r:
    print(*combination)
    return 
  for i in range(previous + 1, n + 1):
    combination.append(i)
    dfs(index + 1, i)
    combination.pop()
dfs(0, 0)