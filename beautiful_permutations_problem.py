"""
================================================================================
PROBLEM: Beautiful Permutations
================================================================================
Overview:
  Given an integer n, find the number of "beautiful" permutations of the set 
  {1, 2, ..., n}. A permutation is considered beautiful if no two adjacent 
  elements have an absolute difference of 1 (i.e., |p[i] - p[i+1]| != 1).

Mathematical / Theoretical Context:
  - This is equivalent to counting Hamiltonian paths on a graph where vertices 
    1..n are connected if |u - v| > 1, or counting permutations without adjacent 
    consecutive values (also related to the Hertzsprung problem / board 
    non-attacking king paths).

Algorithm Strategy:
  1. Backtracking / DFS with Bitmask:
     - For small n (e.g., n <= 10 or 12), use depth-first search to build 
       permutations position by position.
     - Track visited numbers using a bitmask.
     - Only place next number `v` if `|v - last_placed| != 1`.
  2. Bitmask Dynamic Programming (for larger n up to ~15-20):
     - `dp(mask, last_val)`: Stores the number of valid ways to complete a 
       permutation given the bitmask of used numbers and the previously 
       placed number `last_val`.
     - Transition: Iterate through all unused numbers `v` where `abs(v - last_val) != 1`.

Complexity:
  - Time:  O(n^2 * 2^n) using Bitmask DP, or O(N!) with backtracking pruning.
  - Space: O(n * 2^n) — Storage for the bitmask DP table.
================================================================================
"""

n = int(input())
perms = [0] * n
visited = [False] * (n + 1)
output = []
def dfs(n, count):
  if n == count:
    output.append(perms[:])
    return
  for i in range(1, n + 1):
      if visited[i] == False:
        visited[i] = True
        perms[count] = i
        dfs(n, count + 1)
        visited[i] = False
def beautiful():
    beautiful_count = 0
    for p in output:
        is_beautiful = True
        for i in range(len(p) - 1):
            if abs(p[i] - p[i + 1]) == 1:
                is_beautiful = False
                break
        if is_beautiful:
            beautiful_count += 1
    return beautiful_count
dfs(n, 0)
print(beautiful())