"""
Problem: 14. Check the Maze [ID: 9190]

Description:
    Given an n x n binary matrix representing a maze, determine if there exists 
    a valid path from a specified start position to a finish position. 
    In the binary matrix, 0 represents an open cell and 1 represents a wall.
    Movement is restricted to up, down, left, or right.

Input:
    - The first line contains 5 space-separated integers: n (size of matrix), 
      start_x, start_y, end_x, and end_y.
    - The next 'n' lines represent the binary maze matrix.

Output:
    'YES' if the end point is reachable from the start; otherwise, 'NO'.

Constraints:
    - Matrix size 'n': 1 <= n <= 10.
    - Time Limit: 2000ms.
    - Memory Limit: 524288kB.

Example:
    - Sample Input: 3 0 0 2 2 (Size 3, Start 0,0, End 2,2)
    - Sample Output: YES
"""

n, sx, sy, ex, ey = map(int, input().split())
maze = [list(map(int, input().split())) for _ in range(n)]
def check(x, y):
  if x < 0 or x >= n or y < 0 or y >=n or maze[x][y] != 0:
    return
  maze[x][y] = 2
  if x == ex and y == ey:
    return 
  check(x+1, y) #right
  check(x, y+1) #down
  check(x-1, y) #left
  check(x, y-1) #up
check(sx, sy)
if maze[ex][ey] == 2:
  print("YES")
else:
  print("NO")