"""
Problem: 14. Maze Visit Order [ID: 9189]

Description:
    Given an n x m maze consisting of open cells (0) and walls (1), 
    determine the order in which each cell is visited using a Depth-First 
    Search (DFS) algorithm. The search must prioritize movement in a 
    specific order: Up, Left, Right, and finally Down.

Movement Priority:
    At each step, attempt to move in this order:
    1. Up
    2. Left
    3. Right
    4. Down

Input:
    - n m: Two space-separated integers representing the number of rows 
      and columns (1 <= n, m <= 100).
    - n lines: Each containing m space-separated integers (0 for open cell, 
      1 for wall).
    - Starting position: Always top-left corner (0, 0).

Output:
    An n x m matrix where each cell contains an integer representing the 
    order it was visited (starting from 1). If a cell was not visited, 
    place a 0.

Example:
    Input (3x4):
    3 4
    0 0 0 0
    1 0 1 0
    0 0 0 0
    Output:
    1  2  3  4
    0  9  0  5
    10 8  7  6

Technical Constraints:
    - Time Limit: 2000ms.
    - Memory Limit: 524288kB.
"""

n, m = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(n)]
dx = [-1, 0, 0, 1]
dy = [0, -1, 1, 0]
visit = [[0] * m for _ in range(n)]
count = 1
def fill(row, column):
  global count
  visit[row][column] = count
  count += 1
  for i in range(4):
    newx = row + dx[i]
    newy = column + dy[i]
    if newx >= 0 and newy >= 0 and newx < n and newy < m and visit[newx][newy] == 0 and matrix[newx][newy] == 0:
      fill(newx, newy)
if n > 0 and m > 0 and matrix[0][0] == 0:
    fill(0, 0)
for a in visit:
    print(*a)