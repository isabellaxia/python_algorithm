'''
15. Labyrinth

Problem ID: 14067
Time Limit: 1s
Memory Limit: 256MB

Description
You are given a map of a labyrinth, and your task is to find a path from start to end. You can walk left, right, up and down.

Input
The first input line has two integers n and m: the height and width of the map. (1 <= n, m <= 1000)

Then there are n lines of m characters describing the labyrinth. Each character is . (floor), # (wall), A (start), or B (end). There is exactly one A and one B in the input.

Output
First print "YES", if there is a path, and "NO" otherwise.

If there is a path, print the length of the shortest such path and its description as a string consisting of characters L (left), R (right), U (up), and D (down). You can print any valid solution.

Example
Input:
5 8
########
#.A#...#
#.##.B#
#......#
########

Output:
YES
9
LDDRRRRRU
'''

from collections import deque
n, m = map(int, input().split())
matrix = [list(map(str, input().strip())) for _ in range(n)]
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]
moves = ["U", 'D', 'L', 'R']
queue = deque()
visited = [[-1] * m for _ in range(n)]
step = [[''] * m for _ in range(n)]
def bfs(x, y):
  queue.append((x, y))
  visited[x][y] = 0
  while queue:
    r, c = queue.popleft()
    for i in range(4):
      nx = r + dx[i]
      ny = c + dy[i]
      if 0 <= nx < n and 0 <= ny < m and visited[nx][ny] == -1 and matrix[nx][ny] != '#':
        visited[nx][ny] = visited[r][c] + 1
        step[nx][ny] = moves[i]
        queue.append((nx, ny))
for i in range(n):
  for j in range(m):
    if matrix[i][j] == 'A':
      startx, starty = i, j
    if matrix[i][j] == 'B':
      endx, endy = i, j
bfs(startx, starty)
if visited[endx][endy] == -1:
    print("NO")
else:
    print("YES")
    print(visited[endx][endy])
    path = []
    currx, curry = endx, endy
    opposite = {'U' : (1, 0), 'D': (-1, 0), 'L': (0, 1), 'R': (0, -1)}
    while (currx, curry) != (startx, starty):
        char = step[currx][curry]
        path.append(char)
        ox, oy = opposite[char]
        currx += ox
        curry += oy
    print(''.join(reversed(path)))