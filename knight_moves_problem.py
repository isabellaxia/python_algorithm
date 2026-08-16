"""
Problem: 6. Knight Moves (Point-to-Point Grid Shortest Path BFS)
----------------------------------------------------------------
Goal:
    Calculate the minimum number of moves needed for a knight to travel 
    from start position (x1, y1) to target position (x2, y2) on an n x n chessboard.
    Output -1 if the target is unreachable.

Movement Rules:
    - Standard knight "L-shaped" moves (8 directions):
      (dx, dy) in {(1, 2), (1, -2), (-1, 2), (-1, -2),
                   (2, 1), (2, -1), (-2, 1), (-2, -1)}.

Approach:
    1. If the starting position equals the target position, return 0 moves.
    2. Perform Breadth-First Search (BFS) starting from (x1, y1) with distance 0.
    3. Use a queue storing (x, y, distance) and an n x n boolean visited array.
    4. Explore all 8 knight moves from the current cell.
    5. For each valid move (within bounds [0, n-1] and unvisited), mark as visited 
       and append to queue with distance + 1.
    6. Return distance immediately when (x2, y2) is reached.

Complexity:
    - Time Complexity: O(n^2) — each cell on the n x n board is visited at most once.
    - Space Complexity: O(n^2) — for the visited tracking array and BFS queue.
"""

from collections import deque
n = int(input())
sx, sy = map(int, input().split())
ex, ey = map(int, input().split())
dx = [2, 2, -2, -2, 1, 1, -1, -1]
dy = [1, -1, 1, -1, 2, -2, 2, -2]
visited = [[False] * n for _ in range(n)]
def bfs(sx, sy):
  queue = deque([(sx, sy, 1)])
  visited[sx][sy] = True 
  while queue:
    cx, cy, steps = queue.popleft()
    for i in range(8):
      nx = cx + dx[i]
      ny = cy + dy[i]
      if nx == ex and ny == ey:
        print(steps)
        return
      if 0 <= nx < n and 0 <= ny < n and not visited[nx][ny]:
        visited[nx][ny] = True 
        queue.append((nx, ny, steps + 1))
bfs(sx, sy)