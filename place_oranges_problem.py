"""
================================================================================
PROBLEM: Place oranges (Apple Sharing / Partition into at most N parts)
================================================================================
Overview:
  Distribute M identical oranges across N identical plates. Plates are allowed to 
  remain empty, and order does not matter (e.g., (5, 1, 1) and (1, 5, 1) are 
  considered the same).

Mathematical / Recurrence Insight:
  - Let f(m, n) be the number of ways to distribute m oranges on n plates.
  - Case 1: If m < n, some plates must be empty, so f(m, n) = f(m, m).
  - Case 2: If m >= n, we divide the choices into two mutually exclusive sets:
      a. At least one plate is empty: equivalent to distributing m oranges on 
         (n - 1) plates -> f(m, n - 1).
      b. All plates have at least 1 orange: put 1 orange on each of the n plates 
         first, leaving (m - n) oranges to distribute freely across n plates 
         -> f(m - n, n).
      - Combined Recurrence: f(m, n) = f(m, n - 1) + f(m - n, n).

Algorithm Strategy:
  1. Recursion / Dynamic Programming with Base Cases:
     - If m == 0 or n == 1: Return 1 (Only 1 valid way: all empty or all in 1 plate).
     - If m < n: Return f(m, m).
     - Else: Return f(m, n - 1) + f(m - n, n).
  2. Test Case Loop:
     - Read number of test cases t (0 <= t <= 20).
     - Process each test case input pair (M, N) using pre-calculated DP table 
       or memoized recursion.

Constraints:
  - 0 <= t <= 20
  - 1 <= M, N <= 10

Complexity:
  - Time:  O(M * N) per testcase using DP or memoization.
  - Space: O(M * N) — Storage for DP table or recursion call stack.
================================================================================
"""

def dfs(m, n):
  if m == 0:
    return 1
  if n == 1:
    return 1
  if n <= 0 or m < 0:
    return 0
  if n > m:
    return dfs(m, m)
  return dfs(m, n - 1) + dfs(m - n, n)
t = int(input())
for _ in range(t):
    m, n = map(int, input().split())
    print(dfs(m, n)) 
