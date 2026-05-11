'''
Problem: Treasure Matrix II (Problem ID: 9863)

Same as Treasure Matrix I, but with one extra ability:
  - You have a ONE-TIME legendary prop that lets you pass through
    exactly ONE '#' trap cell during your journey.

Grid cells (same as Treasure Matrix I):
  - '#' a trap (normally impassable, but ONE can be bypassed)
  - '*' an accessible empty spot
  - '1'-'9' an accessible spot with that treasure value

Rules:
  - Start at top-left (0,0), exit at bottom-right (n-1, m-1)
  - Move in 4 directions: up, down, left, right
  - No revisiting cells (they disappear after you leave)
  - Top-left is guaranteed to not be a trap
  - The prop can only be used ONCE per path

Goal: Find the MAXIMUM total treasure collectible from entrance to exit,
      using the prop optimally. Output -1 if exit is unreachable even
      with the prop.

Input:
  - Line 1: two integers n and m (1 <= n, m <= 7)
  - Next n lines: m characters each ('#', '*', or digit '1'-'9')

Output:
  - A single integer: max treasure collected, or -1 if unreachable

Example:
  Input:      Output:
  5 6           3
  *****#
  *###2#
  4###*#
  *###1#
  **1##*

Constraints:
  - 1 <= N, M <= 7
  - 0 <= each treasure value <= 9

Approach: DFS with backtracking, same as Treasure Matrix I but add a
          boolean parameter 'prop_used' to track whether the one-time
          trap bypass has been used. Allow entering a '#' cell only if
          prop_used is False, then set it to True for that branch.
'''

n, m = map(int, input().split())
matrix = [list(map(str, input().strip())) for _ in range(n)]
visited = [[False] * m for _ in range(n)]
dx = [0, 0, -1, 1]
dy = [1, -1, 0, 0]
treasure = 0
treasures = []
prop = 1
paths = 0
def dfs(x, y):
  global paths
  global treasure
  global prop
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
    if 0 <= nx < n and 0 <= ny < m and visited[nx][ny] == False:
       if matrix[nx][ny] != '#':
          visited[nx][ny] = True
          dfs(nx, ny)
          visited[nx][ny] =  False
       elif prop == 1:
          visited[nx][ny] = True
          prop = 0
          dfs(nx, ny)
          prop = 1
          visited[nx][ny] = False
  treasure -= val
visited[0][0] = True
dfs(0, 0)
if paths == 0:
  print("-1")
else:
  print(max(treasures))