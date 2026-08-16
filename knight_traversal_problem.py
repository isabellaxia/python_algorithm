"""
Problem: 2. Knight Traversal (Single-Source Shortest Path BFS)
------------------------------------------------------------
Goal:
    Compute the minimum number of steps a knight needs to reach every cell on an 
    n x m chessboard starting from cell (x, y). Print the result as an n x m matrix.

Movement Rules:
    - Standard chess knight moves (8 directions): 
      (dx, dy) in {(1, 2), (1, -2), (-1, 2), (-1, -2),
                   (2, 1), (2, -1), (-2, 1), (-2, -1)}.

Approach:
    1. Initialize an n x m matrix `dist` filled with -1 to represent unreached cells.
    2. Set `dist[x-1][y-1] = 0` for the knight's 1-indexed starting position (x, y).
    3. Perform Breadth-First Search (BFS) starting from (x-1, y-1):
       - Queue stores current cell coordinates (r, c).
       - For each popped cell, explore all 8 knight moves.
       - If a neighbor is within bounds and has a distance of -1 (unvisited), 
         set `dist[next_r][next_c] = dist[r][c] + 1` and push to queue.
    4. Print the resulting matrix line by line, formatting each integer to be 
       left-aligned within 5 spaces.

Complexity:
    - Time Complexity: O(n * m) — each cell on the board is visited at most once.
    - Space Complexity: O(n * m) — for the distance matrix and BFS queue.
"""

from collections import deque
n, m, x, y = map(int, input().split())
x -= 1
y -= 1
matrix = [[-1] * m for _ in range(n)]
dx = [2, 2, -2, -2, 1, 1, -1, -1]
dy = [1, -1, 1, -1, 2, -2, 2, -2]
def bfs(sx, sy):
  queue = deque([(sx, sy, 0)])
  matrix[sx][sy] = 0
  while queue:
    currx, curry, steps = queue.popleft()
    for i in range(8):
      nx = currx + dx[i]
      ny = curry + dy[i]
      if 0 <= nx < n and 0 <= ny < m and matrix[nx][ny] == -1:
        matrix[nx][ny] = steps + 1
        queue.append((nx, ny, steps + 1))
bfs(x, y)
for row in matrix:
  print(''.join(f'{val:<5}' for val in row))