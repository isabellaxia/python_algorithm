'''
Problem: Treasure Matrix (Problem ID: 9862)

An n x m grid representing ruins where each cell is one of:
  - '#' a trap (impassable)
  - '*' an accessible empty spot (no treasure)
  - '1'-'9' an accessible spot with that digit's worth of treasure

Rules:
  - Start at top-left (0,0), exit at bottom-right (n-1, m-1)
  - Move in 4 directions: up, down, left, right
  - Once you leave a cell it disappears — no revisiting
  - Top-left is guaranteed to not be a trap
  - Collect treasure values from digit cells along the path

Goal: Find the MAXIMUM total treasure collectible from entrance to exit.
      Output -1 if the exit is unreachable.

Input:
  - Line 1: two integers n and m (1 <= n, m <= 7)
  - Next n lines: m characters each ('#', '*', or digit '1'-'9')

Output:
  - A single integer: max treasure collected, or -1 if unreachable

Example:
  Input:      Output:
  5 6           6
  1****#
  *###2#
  4###*#
  *###1#
  **1***

Constraints:
  - 1 <= N, M <= 7
  - 0 <= each treasure value <= 9

Approach: DFS with backtracking — mark cells visited before recursing,
          unmark on the way back. Track the max treasure sum whenever
          the bottom-right cell (n-1, m-1) is reached. Initialize
          result as -1 to handle unreachable exit case.
'''

n, m = map(int, input().split())
matrix = [list(map(str, input().strip())) for _ in range(n)]
visited = [[False] * m for _ in range(n)]
dx = [0, 0, -1, 1]
dy = [1, -1, 0, 0]
treasure = 0
treasures = []
paths = 0
def dfs(x, y):
  global paths
  global treasure
  nx = 0
  ny = 0
  val = 0
  if matrix[x][y] != '#' and matrix[x][y] != '*':
    val = int(matrix[x][y])
  treasure += val
  if x == n - 1 and y == m - 1:
    paths += 1
    treasures.append(treasure)
  for i in range(4):
    nx = dx[i] + x
    ny = dy[i] + y 
    if 0 <= nx < n and 0 <= ny < m and visited[nx][ny] == False and matrix[nx][ny] != '#':
      visited[nx][ny] = True
      dfs(nx, ny)
      visited[nx][ny] =  False
  treasure -= val
visited[0][0] = True
dfs(0, 0)
if paths == 0:
  print("-1")
else:
  print(max(treasures))