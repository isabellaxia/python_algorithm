"""
Problem: 16. Pool Counting [ID: 9377]

Description:
    Given an N x M grid representing a field, each cell is either dry land 
    ('.') or a water cell ('W'). A "pool" is a collection of water cells 
    that are connected to each other either horizontally, vertically, 
    or diagonally (8-way connectivity). The goal is to count the total 
    number of distinct pools in the field.

Input:
    - N M: Two integers representing the dimensions of the grid 
      (1 <= N, M <= 100).
    - N lines: Each containing M characters (either '.' or 'W').

Output:
    A single integer representing the total number of pools.

Example:
    Input:
    10 12
    W........WW.
    .WWW.....WWW
    ....WW...WW.
    .........WW.
    .........W..
    ..W......W..
    .W.W.....WW.
    W.W.W.....W.
    .W.W......W.
    ..W.......W.
    Output: 3

Technical Constraints:
    - Time Limit: 1000ms
    - Memory Limit: 524288kB
    - Algorithm: DFS or BFS (Flood Fill) with 8-directional checks.
"""

n, m = map(int, input().split())
matrix = [list(map(int, input().strip())) for _ in range(n)]
count = 0

def dfs (row, column):
  if row < 0 or column < 0 or row >= n or column >= m:
    return
  if matrix[row][column] != 1:
    return
  matrix[row][column] = 2
  dfs(row, column + 1) 
  dfs(row, column - 1) 
  dfs(row + 1, column) 
  dfs(row - 1, column)
  dfs(row + 1, column + 1)
  dfs (row + 1, column - 1)
  dfs(row - 1, column + 1)
  dfs(row - 1, column - 1)
  
for i in range(len(matrix)):
  for j in range(len(matrix[0])):
    if matrix[i][j] == 1:
      count += 1
      dfs(i, j)

print(count)