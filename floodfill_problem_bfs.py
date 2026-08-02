'''
12. Floodfill

Problem Description:
Count how many cells can be reached within an n by n maze, with a start point (x, y). 
You can move up, down, top-left, or bottom-right for each one step.

Input:
- Three space-separated integers in the first line, representing n followed by the 
  start point coordinates x, y.
- Next n lines: each line has n 0s or 1s separated by spaces, where 0s represent 
  empty positions and 1s represent barriers.

Output:
- A single integer representing the number of cells you can reach.

Sample Input:
3 0 0
0 0 0
0 1 0
1 0 1

Sample Output:
3

Constraints:
1 <= n <= 500
'''

from collections import deque
n, x, y = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(n)]
visited = [[False] * n for _ in range(n)]
dx = [1, -1, -1, 1]
dy = [0, 0, -1, 1]
queue = deque()
def bfs(x, y):
  queue.append((x, y))
  visited[x][y] = True
  count = 1
  while queue:
    r, c = queue.popleft()
    for i in range(4):
      nx = r + dx[i]
      ny = c + dy[i]
      if 0 <= nx < n and 0 <= ny < n and matrix[nx][ny] == 0 and not visited[nx][ny]:
        count += 1
        visited[nx][ny] = True
        queue.append((nx, ny))
  return count
print(bfs(x , y))