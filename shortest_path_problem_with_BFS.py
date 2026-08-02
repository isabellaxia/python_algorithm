'''
13. Shortest Path

Description:
Given an n x n binary matrix, with 0 representing an accessible cell and 1 representing a barrier, 
please find the length of the shortest path from the top left corner with (0, 0) to the bottom right corner (n - 1, n - 1). 
For each step, you are allowed to move only up, down, left, or right. If no path exists, output -1.

Input:
The input consists of two parts:
1. The first line contains an integer n (1 <= n <= 10), which represents the size of the matrix.
2. The next n lines each have n numbers, either 0 or 1. A 0 represents an open cell, while a 1 represents a wall.

Output:
The output should consist of a single integer, representing the length of the shortest path from (0, 0) to (n - 1, n - 1), 
i.e., the number of steps required to reach the destination cell along the shortest path. If no such path exists, output -1.

Sample Input:
3
0 0 0
1 0 1
0 0 0

Sample Output:
5
'''

from collections import deque
n = int(input())
matrix = [list(map(int, input().split())) for _ in range(n)]
queue = deque()
dx = [1, -1, 0, 0]
dy = [0, 0, -1, 1]
visited = [[-1] * n for _ in range(n)]
def bfs(x, y):
  queue.append((x, y))
  visited[x][y] = 1
  while queue:
    r, c = queue.popleft()
    for i in range(4):
      nx = r + dx[i]
      ny = c + dy[i]
      if 0 <= nx < n and 0 <= ny < n and visited[nx][ny] == -1 and matrix[nx][ny] == 0:
        visited[nx][ny] = visited[r][c] + 1
        queue.append((nx, ny))
bfs(0, 0)
print(visited[n - 1][n - 1])