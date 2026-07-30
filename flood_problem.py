"""
================================================================================
PROBLEM: Flood (Flood Fill / Connected Components on Grid)
================================================================================
Overview:
  Farmer John has an N x N field composed of:
    - '-' representing flat patches (cannot flood).
    - '_' representing patches with ditches (can flood if connected to a flood source).
    - '*' representing the faucet patch (the starting point of the flood).

  The faucet patch '*' floods first. The flood then spreads to any orthogonally 
  adjacent ditch patch ('_'). Flat patches ('-') act as barriers and block the flood.
  Determine the total number of patches (including the faucet '*') that become flooded.

Key Constraints & Insights:
  - Grid Size: N <= 200 (N x N <= 40,000 cells).
  - Traversal: A standard Breadth-First Search (BFS) or Depth-First Search (DFS) 
    starting from the faucet '*' cell will visit every reachable ditch patch ('_').
  - Reachability: A neighbor cell (nr, nc) can be flooded if:
      1. It is within bounds (0 <= nr < N and 0 <= nc < N).
      2. It has not been visited/flooded yet.
      3. Its terrain is a ditch ('_').

Algorithm Strategy:
  1. Find Faucet:
     - Scan the input grid to locate the coordinates (r, c) of '*'.
  2. Breadth-First Search (BFS):
     - Use a queue initialized with the starting faucet cell `(start_r, start_c)`.
     - Maintain a 2D boolean array `visited` to mark flooded patches.
     - Increment a counter `flooded_count = 1` (to account for the faucet itself).
     - While the queue is not empty:
       - Dequeue the current cell `(r, c)`.
       - For each orthogonal direction (up, down, left, right):
         - Check if the neighbor `(nr, nc)` is valid and grid[nr][nc] == '_'.
         - If valid and not visited, mark `visited[nr][nc] = True`, increment 
           `flooded_count`, and push `(nr, nc)` to the queue.
  3. Output:
     - Return/print `flooded_count`.

Complexity:
  - Time:  O(N^2) — each cell is processed at most once (40,000 operations max).
  - Space: O(N^2) — for the `visited` array and BFS queue.
================================================================================
"""

n = int(input())
matrix = [list(map(str, input().strip())) for _ in range(n)]
visited = [[False] * n for _ in range(n)]
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]
count = 1
start_x, start_y = -1, -1
for i in range(n):
  for j in range(n):
    if matrix[i][j] == '*':
      start_x, start_y = i, j
def dfs(x, y):
  global count
  visited[x][y] = True
  for i in range(4):
    nx = x + dx[i]
    ny = y + dy[i]
    if 0 <= nx < n and 0 <= ny < n:
      if matrix[nx][ny] == '_' and not visited[nx][ny]:
        count += 1
        dfs(nx, ny)
dfs(start_x, start_y)
print(count)