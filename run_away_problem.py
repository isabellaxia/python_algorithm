"""
Problem: 3. Run away (3D Grid Shortest Path BFS)
------------------------------------------------
Goal:
    Find the minimum time needed for Ignatius to escape from position (0, 0, 0) 
    to the exit at (A-1, B-1, C-1) in a 3D grid of size A x B x C before or 
    at time T. Output -1 if the exit is unreachable within T minutes.

Movement Rules:
    - In 1 minute, Ignatius can move to any of the 6 adjacent coordinates in 3D space:
      (dx, dy, dz) in {(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)}.
    - 0 represents an open space, 1 represents a wall.

Approach:
    1. Perform Breadth-First Search (BFS) starting from (0, 0, 0) at time 0.
    2. Pruning Optimization: If Manhattan distance to exit > T - current_time, 
       skip further expansion.
    3. Use a 3D visited array (or distance array) to ensure each cell is visited 
       at most once.
    4. If (A-1, B-1, C-1) is reached and time <= T, return time. 
       If queue empties or minimum time > T, output -1.

Complexity:
    - Time Complexity: O(A * B * C) per test case — each 3D cell visited at most once.
    - Space Complexity: O(A * B * C) for storing the 3D grid, visited array, and BFS queue.
"""

from collections import deque 
k = int(input())
for _ in range(k):
  a, b, c, t = map(int, input().split())
  grid = []
  for _ in range(a):
    matrix = []
    for _ in range(b):
      matrix.append(list(map(int, input().split())))
    grid.append(matrix)
  dz = [0, 0, 0, 0, -1, 1]
  dx = [1, -1, 0, 0, 0, 0]
  dy = [0, 0, -1, 1, 0, 0]
  def bfs():
    queue = deque([(0, 0, 0, 0)])
    visited = [[[False] * c for _ in range(b)] for _ in range(a)]
    visited[0][0][0] = True 
    while queue:
      cz, cx, cy, steps = queue.popleft()
      if cz == a - 1 and cx == b - 1 and cy == c - 1:
        return steps if steps <= t else -1 
      if steps >= t:
        continue 
      for i in range(6):
        nz = cz + dz[i] 
        nx = cx + dx[i]
        ny = cy + dy[i]
        if 0 <= nz < a and 0 <= nx < b and 0 <= ny < c:
          if not visited[nz][nx][ny] and grid[nz][nx][ny] == 0:
            visited[nz][nx][ny] = True 
            queue.append((nz, nx, ny, steps + 1))
    return -1 
print(bfs())