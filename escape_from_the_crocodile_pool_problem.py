"""
================================================================================
PROBLEM: Escape from the Crocodile Pool
================================================================================
Overview:
  Given an N x N grid of crocodiles ('.') and leaf boats ('#'), count how many 
  leaf boats contain at least one "safe position".

Key Definitions:
  - Leaf Boat: A 4-directionally connected component of '#' cells.
  - Safe Position: A '#' cell whose 8 surrounding neighbors (up, down, left, 
    right, and 4 diagonals) are ALL '#' cells (i.e., no adjacent crocodiles).

Algorithm Strategy:
  1. 8-Neighbor Check: A cell (r, c) is safe if all 8 neighbors are within 
     bounds and equal to '#'.
  2. Boat Traversal: Use 4-directional BFS/DFS to explore each connected '#' 
     component.
  3. Counting: Maintain a flag per component to check if any constituent cell 
     is safe. If true, increment the total safe boat count.

Complexity:
  - Time:  O(N^2) — Each cell is processed a constant number of times.
  - Space: O(N^2) — Storage for the visited array and traversal queue.
================================================================================
"""

n = int(input())
matrix = [list(map(str, input().strip())) for _ in range(n)]
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]
visited = [[False] * n for _ in range(n)]
is_safe = False
def safe(x, y):
  if 0 < x < n - 1 and 0 < y < n - 1:
    return (matrix[x-1][y] == '#' and matrix[x+1][y] == '#' and matrix[x][y-1] == '#' and matrix[x][y+1] == '#')
def dfs(x, y):
  global is_safe
  visited[x][y] = True
  if safe(x, y):
      is_safe = True
  for i in range(4):
    nx, ny = dx[i] + x, dy[i] + y 
    if 0 < nx < n - 1 and 0 < ny < n - 1 and visited[nx][ny] == False and matrix[nx][ny] == '#':
      dfs(nx, ny)
  return is_safe
count = 0
for a in range(n):
  for b in range(n):
    if matrix[a][b] == '#' and not visited[a][b]:
        is_safe = False
        if dfs(a, b):
          count += 1
print(count)