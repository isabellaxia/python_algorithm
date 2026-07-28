"""
================================================================================
PROBLEM: Splitting of natural numbers (Integer Partition Generation)
================================================================================
Overview:
  Given a natural number n (2 <= n <= 25), generate all possible ways to split n 
  into the sum of several positive natural numbers strictly less than n. Print 
  each partition formatted as "n=a+b+c..." in non-decreasing order of terms to 
  avoid duplicate permutations.

Key Requirements:
  - Strict Partition Constraint: The single term `n` itself is excluded (each 
    term must be strictly less than n, meaning at least 2 parts are required).
  - Non-Decreasing Order: Terms within a partition must satisfy 
    a_1 <= a_2 <= ... <= a_k to ensure unique partitions and standard 
    lexicographical output.
  - Formatting: Print directly as `n=x+y+z` without spaces around the operators.

Algorithm Strategy:
  1. Recursive Backtracking / Depth-First Search (DFS):
     - Function parameters: `(remaining_sum, min_val, current_path)`
     - `remaining_sum`: Amount left to partition.
     - `min_val`: The lower bound for the next term to guarantee non-decreasing order.
     - `current_path`: List storing current numbers in the sum.
  2. Recursive Step:
     - Iterate `val` from `min_val` up to `remaining_sum`.
     - Append `val` to `current_path`.
     - Recurse with `remaining_sum - val` and `min_val = val`.
     - Backtrack by popping `val`.
  3. Base Case & Formatting:
     - When `remaining_sum == 0`:
       - If `len(current_path) > 1` (excludes the single term `n`), join terms with 
         `+` and print in the required format `n=a+b+c`.

Constraints:
  - 2 <= n <= 25
  - Number of partitions for n = 25 is p(25) - 1 = 1,957 (executes virtually 
    instantaneously).

Complexity:
  - Time:  O(p(n)) — proportional to the number of partitions of n (p(25) = 1,958).
  - Space: O(n) — maximum recursion depth bounded by n.
================================================================================
"""

n = int(input())
equations = []
def dfs(current, start):
  if current == n:
    if len(equations) > 1:
      parts = '+'.join(map(str, equations))
      print(f"{n}={parts}")
    return 
  for i in range(start, n):
    if current + i > n:
      break 
    equations.append(i)
    dfs(current + i, i)
    equations.pop()
dfs(0, 1)