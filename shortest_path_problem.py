"""
Problem: 12. Shortest Path [ID: 9191]

Description:
    Given an n x n binary matrix where '0' represents an accessible cell and 
    '1' represents a barrier, find the length of the shortest path from the 
    top-left corner (0, 0) to the bottom-right corner (n-1, n-1). You are 
    allowed to move only up, down, left, or right.

Input:
    - An integer n (1 <= n <= 10), representing the size of the matrix.
    - n lines, each containing n integers (0 or 1).

Output:
    A single integer representing the number of steps in the shortest path. 
    If no path exists, output -1.

Example:
    Input:
    3
    0 0 0
    1 0 1
    0 0 0
    Output: 5
    Explanation: The path is (0,0) -> (0,1) -> (1,1) -> (2,1) -> (2,2).
    Total cells in path = 5.

Technical Constraints:
    - Time Limit: 2000ms
    - Memory Limit: 524288kB
    - Algorithm Hint: Use Breadth-First Search (BFS) to find the shortest 
      path in an unweighted grid.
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
        all_lengths.append(length)
    
    else:
     for i in range(4):
         nx = x + dx[i]
         ny = y + dy[i]
         if out_of_bounds(nx, ny) == False and visited[nx][ny] == 0 and grid[nx][ny] != 1:
             floodfill(nx, ny)
    
    visited[x][y] = 0 # undo, pick up the breadcrumb 
    length -= 1 # we step back. length - 1 
    
floodfill(start_x, start_y)
if all_lengths:
    print(min(all_lengths))
else:
    print(-1)