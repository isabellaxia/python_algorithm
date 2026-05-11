'''
Problem: Maze (Problem ID: 1226)

Given an n x m rectangular maze, count the number of different paths
from the top-left corner to the bottom-right corner.

Grid cells:
  - '#' wall (impassable)
  - '*' empty cell (passable)
  - Top-left and bottom-right are always '*'

Rules:
  - Move in 4 directions: up, down, left, right
  - Cannot visit the same cell twice in a single path

Goal: Count ALL distinct valid paths from (0,0) to (n-1, m-1).

Input:
  - Line 1: two integers n and m (1 <= n, m <= 6)
  - Next n lines: m characters each ('#' or '*')

Output:
  - A single integer: the total number of distinct paths

Examples:
  Input 1:      Output 1:      Input 2:        Output 2:
  5 6             2             6 6             1262816
  *****#                        ******
  *###*#                        (all *)
  *###*#
  *###*#
  *###**
  ******

Constraints:
  - 1 <= n, m <= 6

Approach: DFS with backtracking — mark cells visited before recursing,
          unmark on the way back, increment a counter each time
          the bottom-right cell is reached.
'''

n, m = map(int, input().split())
matrix = [list(map(str, input().strip())) for _ in range(n)]
visited = [[False] * m for _ in range(n)]
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]
nx = 0
ny = 0
paths = 0
def dfs(x, y):
  global paths
  if x == n - 1 and y == m - 1:
    paths += 1
  for i in range(4):
    nx = x + dx[i]
    ny = y + dy[i]
    if 0 <= nx < n and 0 <= ny < m and visited[nx][ny] == False and matrix[nx][ny] != '#':
      visited[nx][ny] = True
      dfs(nx, ny)
      visited[nx][ny] = False
visited[0][0] = True
dfs(0, 0)
print(paths)