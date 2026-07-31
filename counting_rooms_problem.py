"""
================================================================================
PROBLEM: Counting Rooms (Easy) - CSES / Grid Connected Components
================================================================================
Overview:
  Given an n x m grid map of a building where '.' represents floor squares and 
  '#' represents wall squares, count the total number of rooms. A room is a 
  maximal connected component of orthogonally adjacent floor squares ('.').

Key Constraints & Insights:
  - Grid Size: 1 <= n, m <= 100 (Extremely small grid, max 10,000 cells).
  - Problem Type: Standard Connected Components on a 2D Grid.
  - Traversal Strategy: Iterate through every cell in the grid. Whenever an 
    unvisited floor cell ('.') is encountered:
      1. Increment room count by 1.
      2. Flood fill (using BFS, DFS, or Disjoint Set Union) to mark all 
         connected floor cells as visited.

Algorithm Strategy:
  1. Grid Traversal:
     - Initialize `room_count = 0` and a 2D boolean array `visited[n][m]`.
  2. Breadth-First Search (BFS) / Flood Fill:
     - Loop through each cell `(r, c)` from `0` to `n - 1` and `0` to `m - 1`.
     - If `grid[r][c] == '.'` and `visited[r][c] == False`:
       - Increment `room_count += 1`.
       - Push `(r, c)` to a BFS queue and mark `visited[r][c] = True`.
       - While queue is not empty, pop `(curr_r, curr_c)` and explore 4 orthogonal directions:
         - Up `(-1, 0)`, Down `(1, 0)`, Left `(0, -1)`, Right `(0, 1)`.
         - For each neighbor `(nr, nc)`:
           - Check bounds: `0 <= nr < n` and `0 <= nc < m`.
           - If `grid[nr][nc] == '.'` and `not visited[nr][nc]`:
             - Mark `visited[nr][nc] = True`.
             - Push `(nr, nc)` to queue.
  3. Output:
     - Output `room_count`.

Complexity:
  - Time:  O(n * m) — each cell is visited at most once (max 10,000 operations).
  - Space: O(n * m) — for the `visited` grid and BFS queue.
================================================================================
"""

import sys
sys.setrecursionlimit(20000)
n, m = map(int, input().split())
matrix = [list(map(str, input().strip())) for _ in range(n)]
count = 0
dx = [0, 0, -1, 1]
dy = [-1, 1, 0, 0]
def dfs(r, c):
  matrix[r][c] = 'v'
  for i in range(4):
    nx = r + dx[i]
    ny = c + dy[i]
    if 0 <= nx < n and 0 <= ny < m and matrix[nx][ny] == '.':
      dfs(nx, ny)
for i in range(n):
  for j in range(m):
    if matrix[i][j] == '.':
      count += 1
      dfs(i, j)
print(count)