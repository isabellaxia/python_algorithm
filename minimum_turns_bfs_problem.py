"""
Problem: 8. Minimum Turns (Grid Shortest Path / Ray BFS)
-------------------------------------------------------
Goal:
    Find the minimum number of turns (changes of direction) needed to move from 
    a starting cell to a target cell in an n x m grid (0 = walkable, 1 = obstacle).
    Output -1 if the destination is unreachable.

Approach:
    1. Instead of moving 1 cell at a time, each move consists of walking in a single 
       direction as far as possible (until hitting an obstacle or grid boundary).
    2. Model each continuous straight-line ray as 1 turn cost:
       - Maintain a `turns` 2D array initialized to infinity (or -1).
       - Start at (x1, y1) with 0 turns.
    3. Perform Breadth-First Search (BFS):
       - For the current cell (r, c), iterate in all 4 orthogonal directions.
       - For each direction, shoot a ray (step forward cell-by-cell in that direction):
         - Stop if an obstacle or boundary is reached.
         - If the step reaches a cell with a higher recorded turn count than current_turns + 1 
           (or unvisited), update its turn count and enqueue it.
         - If it reaches a cell that was already reached with fewer turns, we can stop the ray 
           early along that line.
    4. Return `turns[x2][y2] - 1` (since moving in the initial direction is not a "turn", or 
       count changes in direction explicitly in state state=(r, c, dir)).

Complexity:
    - Time Complexity: O(n * m * max(n, m)) worst-case, but effectively O(n * m) with 
      proper distance-based visited state pruning.
    - Space Complexity: O(n * m) for the distance/turn tracking matrix and BFS queue.
"""

from collections import deque
n, m = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(n)]
sx, sy, ex, ey = map(int, input().split())
sx -= 1
sy -= 1
ex -= 1
ey -= 1
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]
dist = [[float('inf')] * m for _ in range(n)]
def bfs(sx, sy):
  if sx == ex and sy == ey:
      print(0)
      return
  queue = deque([(sx, sy)])
  dist[sx][sy] = 0
  while queue:
    x, y = queue.popleft()
    if x == ex and y == ey:
          print(dist[x][y] - 1)
          return
    for i in range(4):
      nx = x + dx[i]
      ny = y + dy[i]
      while 0 <= nx < n and 0 <= ny < m and matrix[nx][ny] == 0:
        if dist[nx][ny] < dist[x][y] + 1:
            break
        if dist[nx][ny] > dist[x][y] + 1:
          dist[nx][ny] = dist[x][y] + 1
          queue.append((nx, ny))
        nx += dx[i]
        ny += dy[i]
  print(-1)
bfs(sx, sy)