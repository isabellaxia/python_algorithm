"""
================================================================================
PROBLEM: N Queens Problem
================================================================================
Overview:
  Given an n x n chessboard, determine the total number of distinct ways to 
  place n queens such that no two queens attack each other (i.e., no two queens 
  share the same row, column, or diagonal).

Key Properties & Insights:
  - Row-by-Row Placement: Place exactly one queen per row (from row 0 to n-1) 
    to automatically eliminate row conflicts.
  - Efficient Conflict Tracking via Bitmasks:
    - Columns: Track occupied columns using a bitmask of size n.
    - Main Diagonals (\): Track occupied main diagonals using a bitmask shifted 
      left at each step.
    - Anti-Diagonals (/): Track occupied anti-diagonals using a bitmask shifted 
      right at each step.

Algorithm Strategy:
  1. Backtracking with Bit manipulation:
     - Compute `OK = (1 << n) - 1`, representing all available column slots.
     - Recursively pass three bitmasks representing occupied columns (`cols`), 
       occupied main diagonals (`diag1`), and occupied anti-diagonals (`diag2`).
     - Available spots for the current row: `poss = OK & ~(cols | diag1 | diag2)`.
     - Iteratively extract the lowest set bit (`p = poss & -poss`), place a queen, 
       and recurse to row + 1 with updated bitmasks:
         - New cols:  `cols | p`
         - New diag1: `(diag1 | p) << 1`
         - New diag2: `(diag2 | p) >> 1`
  2. Base Case: When `cols == OK`, all n queens have been successfully placed, 
     so increment the global solution count.

Constraints:
  - 1 <= n <= 12

Complexity:
  - Time:  O(N!) — Backtracking through valid placements with bitwise efficiency.
  - Space: O(N) — Recursion stack depth is at most N.
================================================================================
"""

n = int(input())
total = 0
board = [[False] * n for _ in range(n)]
def check(row, col):
  for c in range(col):
    if board[row][c] == True:
      return False
  r = row - 1
  c = col - 1
  while r >= 0 and c >= 0:
    if board[r][c] == True:
      return False
    r -= 1
    c -= 1
  r = row + 1
  c = col - 1
  while r < n and c >= 0:
    if board[r][c] == True:
      return False
    r += 1
    c -= 1
  return True
def dfs(col):
  global total
  if col == n:
    total += 1
    return
  for row in range(n):
    if check(row, col):
      board[row][col] = True
      dfs(col + 1)
      board[row][col] = False
dfs(0)
print(total)