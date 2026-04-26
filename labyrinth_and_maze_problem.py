'''
Problem 15: Labyrinth and Maze (ID: 1013) | 100pts | Bonus Problem
Time Limit: 1000ms | Memory Limit: 65535kB

Description:
    A mouse navigates an n×n grid from upper-left (0,0) to lower-right (n-1,n-1).
    Cannot visit a cell more than once.
    Movement: up, down, left, right.
    Find the NUMBER OF shortest paths and the LENGTH of the shortest path.

Input:
    Line 1:     n               (grid size, n < 50)
    Lines 2+:   n numbers per row, either 0 or 1
                0 = passable, 1 = wall (cannot pass through)

Output:
    Line 1: number of shortest paths from (0,0) to (n-1,n-1)
    Line 2: length of the shortest path

Constraints:
    n < 50

Examples:
    n=5, grid has walls at various cells → 1 shortest path, length 9

Approach:
    Backtracking DFS — same flood fill as Problem 14.
    Track all path lengths that reach (n-1,n-1).
    Answer: count of paths matching min length, and the min length itself.
    Note: n<50 may be tight for pure DFS — consider BFS for shortest path length
    then DFS only to count paths of exactly that length.
'''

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
count = 0
floodfill(start_x, start_y)
for i in range(len(all_lengths)):
    if all_lengths[i] == min(all_lengths):
        count += 1
print(count)
if all_lengths:
    print(min(all_lengths))
else:
    print(-1)