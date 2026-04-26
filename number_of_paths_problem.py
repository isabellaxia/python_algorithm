"""
Problem: 13. Number of Paths [ID: 9192]

Description:
    Given an n x n maze, find the total number of unique paths from the 
    top-left corner (0, 0) to the bottom-right corner (n - 1, n - 1). 
    Movement is restricted to up, down, left, and right. To prevent 
    infinite loops, you cannot visit the same cell twice within a single 
    path.

Cell Types:
    - 0: Empty cell (passable).
    - 1: Wall (impassable).

Input:
    - An integer n (1 <= n <= 10), the size of the grid.
    - n lines representing the maze (n integers per line).

Output:
    An integer representing the total count of valid paths from start to end.

Example:
    Input:
    2
    0 0
    1 0
    Output: 1
    Explanation: The only valid path is (0,0) -> (0,1) -> (1,1).

Technical Constraints:
    - Time Limit: 2000ms.
    - Memory Limit: 512MB.
    - Algorithm Hint: Use backtracking (DFS) to explore all possible 
      non-repeating routes.
"""

n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]

visited = [[False]*n for _ in range(n)]
all_lengths = []

def out_of_bounds(x, y):
    return x < 0 or x >= n or y < 0 or y >= n

# find start
start_x = 0 
start_y = 0
            
dx = [0, 0, -1, 1]
dy = [-1, 1, 0, 0]
number_of_paths = 0
length = 0
            
# Find shortest Path 
def floodfill(x, y):
    global length
    visited[x][y] = 1
    length += 1 # count 
    if x == n - 1 and y == n - 1:
        global number_of_paths
        number_of_paths += 1
    
    else:
     for i in range(4):
         nx = x + dx[i]
         ny = y + dy[i]
         if out_of_bounds(nx, ny) == False and visited[nx][ny] == 0 and grid[nx][ny] != 1:
             floodfill(nx, ny)
    
    visited[x][y] = 0 # undo, pick up the breadcrumb 
    length -= 1 # we step back. length - 1 
    
floodfill(start_x, start_y)
print(number_of_paths)