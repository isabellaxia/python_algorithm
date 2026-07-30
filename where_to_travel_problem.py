"""
================================================================================
PROBLEM: Where to Travel (Grid BFS Shortest Path)
================================================================================
Overview:
  Given an N x N grid map containing:
    - '@': Starting location
    - 'B': Beach destination
    - 'M': Mountains destination
    - 'X': Impassable barricade / roadblock
    - '.': Open path

  Find the closest vacation spot ('B' or 'M') from the start point '@'.
  - If Beach is closer, output: "Beach <distance>"
  - If Mountains are closer, output: "Mountains <distance>"
  - If tied, output: "Either <distance>"

Key Constraints & Insights:
  - Grid Size: 2 <= N <= 5 (Extremely small grid).
  - Shortest Path: Standard Breadth-First Search (BFS) starting from '@' guarantees 
    finding the shortest path to both destinations in level-order.
  - Multi-destination Search: A single BFS from '@' can find the minimum distance 
    to all reachable 'B' and 'M' cells.

Algorithm Strategy:
  1. Locate Starting Point:
     - Find row and column coordinates of '@'.
  2. Multi-Target BFS Traversal:
     - Use a queue initialized with `(start_r, start_c, 0)` representing `(r, c, dist)`.
     - Track `min_b = infinity` and `min_m = infinity`.
     - Explore orthogonally adjacent cells `(nr, nc)`:
       - Skip if out of bounds, visited, or grid[nr][nc] == 'X'.
       - If cell contains 'B', update `min_b = min(min_b, dist + 1)`.
       - If cell contains 'M', update `min_m = min(min_m, dist + 1)`.
  3. Compare & Format Output:
     - If `min_b < min_m`: print `"Beach " + min_b`
     - If `min_m < min_b`: print `"Mountains " + min_m`
     - If `min_b == min_m`: print `"Either " + min_b`

Complexity:
  - Time:  O(N^2) — visits at most 25 cells (executes in <1ms).
  - Space: O(N^2) — for BFS queue and visited tracking.
================================================================================
"""

n = int(input())
matrix = [list(map(str, input().split())) for _ in range(n)]
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]
min_dist = [[float('inf')] * n for _ in range(n)]
best_dist = float('inf')
foundb = False
foundm = False
def dfs(x, y, curr_dist):
  global best_dist, foundb, foundm
  if curr_dist > best_dist:
    return 
  if curr_dist >= min_dist[x][y]:
    return 
  min_dist[x][y] = curr_dist 
  if matrix[x][y] == 'B' or matrix[x][y] == 'M':
    if curr_dist < best_dist:
      best_dist = curr_dist
      foundb = (matrix[x][y] == 'B')
      foundm = (matrix[x][y] == 'M')
    elif curr_dist == best_dist:
      if matrix[x][y] == 'B':
        foundb = True 
      if matrix[x][y] == 'M':
        foundm = True
    return
  for i in range(4):
    nx, ny = x + dx[i], y + dy[i]
    if 0 <= nx < n and 0 <= ny < n and matrix[nx][ny] != 'X':
      dfs(nx, ny, curr_dist + 1)
startx, starty = -1, -1
for i in range(n):
  for j in range(n):
    if matrix[i][j] == '@':
      startx, starty = i, j
      break
  if startx != -1:
    break 
dfs(startx, starty, 0)
if foundb and foundm:
  print(f'Either {best_dist}')
elif foundb:
  print(f'Beach {best_dist}')
elif foundm:
  print(f'Mountains {best_dist}') 