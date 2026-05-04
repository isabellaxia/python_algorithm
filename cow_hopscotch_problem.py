'''
Problem: Cow Hopscotch Bronze (Problem ID: 15189)

Played on an R x C grid (2 <= R <= 15, 2 <= C <= 15) where each cell is
colored either Red ('R') or Blue ('B'). Start at the top-left, reach the
bottom-right via a sequence of valid jumps.

A jump is valid if and only if ALL three conditions are met:
  1. The destination square is a DIFFERENT color than the current square
  2. The destination is at least one row BELOW the current square
  3. The destination is at least one column to the RIGHT of the current square

Goal: Count the number of different valid jump sequences from
      top-left to bottom-right.

Input:
  - Line 1: two integers R and C
  - Next R lines: a string of C characters, each either 'R' or 'B'

Output:
  - A single integer: the number of valid paths

Example:
  Input:       Output:
  4 4            3
  RRRR
  RRBR
  RBBR
  RRRR

Approach: Dynamic programming where dp[i][j] = number of ways to reach
          cell (i, j), summing over all valid predecessor cells.
'''

r, c = map(int, input().split())
matrix = [list(map(str, input().strip())) for _ in range(r)]
paths = 0
def dfs(x, y):
  global paths
  if x == r - 1 and y == c - 1:
    paths += 1
    return
  for i in range(x + 1, r):
    for j in range(y + 1, c):
      if matrix[x][y] != matrix[i][j]:
        dfs(i, j)
dfs(0, 0)
print(paths)