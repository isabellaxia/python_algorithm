"""
================================================================================
PROBLEM: N Rooks Problem
================================================================================
Overview:
  Given an n x n chessboard, count the total number of valid ways to place n 
  rooks such that no two rooks share the same row or column.

Mathematical Insight:
  - Placing n non-attacking rooks on an n x n board requires placing exactly 1 
    rook in each row and each column.
  - For the 1st row, there are n choices (columns 1 through n).
  - For the 2nd row, there are (n - 1) remaining column choices.
  - Continuing this process for all n rows yields n * (n - 1) * ... * 1 = n! 
    total valid configurations.

Algorithm Strategy:
  1. Direct Factorial Computation: Simply calculate n! (n factorial) for the 
     given integer n.
  2. Alternative (Backtracking/Permutations): Alternatively, generate or count 
     all permutations of column indices [1...n], which totaling n! permutations.

Constraints:
  - 1 <= n <= 10

Complexity:
  - Time:  O(n) — Computing n! directly via iterative multiplication.
  - Space: O(1) — Constant space required.
================================================================================
"""

n = int(input())
total = 0
col = [False] * n 
def dfs(row):
  global total
  if n == row:
    total += 1
    return
  for c in range(n):
    if col[c] == False:
      col[c] = True
      dfs(row + 1)
      col[c] = False
dfs(0)
print(total)