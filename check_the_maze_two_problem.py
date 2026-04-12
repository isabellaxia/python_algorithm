"""
Problem: 15. Check the Maze 2

Description:
    Determine if a path exists through an 'n x m' maze from the top-left corner (0, 0) 
    to the bottom-right corner (n - 1, m - 1). The maze uses '.' to represent open 
    cells and '#' to represent walls. Movements are restricted to up, down, or 
    right from any position.

Input:
    - First line: Two space-separated integers, n and m (1 <= n, m <= 10).
    - Next n lines: The character matrix representing the maze.

Output:
    'YES' if the destination is reachable; 'NO' otherwise.

Example:
    Input:
        3 3
        .##
        ..#
        #..
    Output: YES

Technical Constraints:
    - Time Limit: 2000ms
    - Memory Limit: 524288kB
"""

n, m = map(int, input().split())
maze = []
for i in range(n):
  maze.append(list(input()))
def fill(r, c):
  if r < 0 or r >= n or c < 0 or c >= m or maze[r][c] != '.':
    return False
  maze[r][c] = '#'
  if r == n - 1 and c == m - 1:
    return True
  if fill(r + 1, c) or fill(r-1, c) or fill(r, c + 1):
      return True
if fill(0, 0):
  print("YES")
else:
  print("NO")