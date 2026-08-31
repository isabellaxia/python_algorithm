"""
Problem: 14. Milk Tea Trip (Examples Explanation & Constraints)
---------------------------------------------------------------
Goal:
    Find the minimum total time (distance) for Yudada ('Y') to travel to a 
    milk tea shop ('Q') and then proceed to Hongdada's house ('H') on an n x m grid.
    If no valid route exists through any milk tea shop, output "no way".

Complexity:
    - Time Complexity: O(n * m) — two 2D grid BFS traversals visit each cell at most once.
    - Space Complexity: O(n * m) — for distance arrays and the BFS queue.
"""

from collections import deque 
n, m = map(int, input().split())
matrix = [list(map(str, input().strip())) for _ in range(n)]
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]
def bfs(sx, sy):
  queue = deque([(sx, sy, 0)])
  dist = {}
  dist[(sx, sy)] = 0
  while queue:
    x, y, steps = queue.popleft()
    for i in range(4):
      nx = x + dx[i]
      ny = y + dy[i]
      if 0 <= nx < n and 0 <= ny < m and (nx, ny) not in dist and matrix[nx][ny] != '#':
        dist[(nx, ny)] = steps + 1
        queue.append((nx, ny, steps + 1))
  return dist 
starty = 0
starth = 0
q = 0
for i in range(n):
  for j in range(m):
    if matrix[i][j] == 'Y':
      starty = (i, j)
    elif matrix[i][j] == 'H':
      starth = (i, j)
    elif matrix[i][j] == 'Q':
      q = (i, j)
disty = bfs(starty[0], starty[1])
distq = bfs(q[0], q[1])
if q in disty and starth in distq:
  print(disty[q] + distq[starth])
else:
  print('no way')