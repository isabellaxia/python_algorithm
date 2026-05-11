'''
Problem: Knight's Tour (Problem ID: 7788)

Given an n x m chessboard and a starting position (x, y) for a knight,
count the number of ways the knight can visit every square exactly once
(without passing through the same square twice).

Knight moves (L-shaped, standard chess):
  All 8 possible (+/-1, +/-2) and (+/-2, +/-1) offsets

Goal: Count ALL distinct complete tours starting from (x, y).
      Output 0 if no complete tour is possible.

Input:
  - A single line with four integers: n, m, x, y
    where (x, y) is the starting position (0-indexed)

Output:
  - A single integer: total number of valid complete tours,
    or 0 if none exist

Example:
  Input:    Output:
  5 4 0 0    32

  (5x4 board, starting at top-left corner, has 32 valid knight's tours)

Constraints:
  - 1 <= m, n <= 9
  - 0 <= x <= n-1
  - 0 <= y <= m-1

Approach: DFS with backtracking — mark cells visited, try all 8 knight
          moves recursively, unmark on backtrack. Increment counter
          when all n*m cells have been visited.
'''

n, m, x, y = map(int, input().split())
visited = [[False] * m for _ in range(n)]
tours = 0
dx = [1, 1, 2, 2, -2, -2, -1, -1]
dy = [2, -2, 1, -1, 1, -1, 2, -2]
nx = 0
ny = 0
def dfs(x, y, steps):
  global tours
  if steps == n * m:
    tours += 1
  for i in range(8):
    nx = x + dx[i]
    ny = y + dy[i]
    if 0 <= nx < n and 0 <= ny < m and visited[nx][ny] == False:
      visited[nx][ny] = True
      dfs(nx, ny, steps + 1)
      visited[nx][ny] = False
visited[x][y] = True
dfs(x, y, 1)
print(tours)