"""
Problem: 12. Floodfill [ID: 7421]

Description:
    In an n x n maze, count how many empty cells are reachable starting from 
    a given coordinate (x, y). From any cell, you can move in four 
    specific directions: up, down, top-left, or bottom-right.

Movement Rules:
    Valid moves from (r, c):
    - Up: (r-1, c)
    - Down: (r+1, c)
    - Top-left: (r-1, c-1)
    - Bottom-right: (r+1, c+1)

Input:
    - n x y: Three integers representing maze size and the starting point.
    - n lines: Each containing n integers (0 for empty, 1 for barrier).

Output:
    A single integer representing the total number of reachable cells 
    (including the starting cell).

Example:
    Input:
    3 0 0
    0 0 0
    0 1 0
    1 0 1
    Output: 3

Technical Constraints:
    - 1 <= n <= 500.
    - Time Limit: 200ms.
    - Memory Limit: 512M.
"""

line1 = list(map(int, input().split()))
n = line1[0]
startX, startY = line1[1], line1[2]

matrix = []
for _ in range(n):
    matrix.append(list(map(int, input().split())))

dx = [-1, 1, -1, 1]
dy = [0, 0, -1, 1]


visited = [[False] * n for _ in range(n)]
cnt = 0  

def isValid(new_x, new_y):
    
    if(new_x >= 0 and new_x < n and new_y >= 0 and 
        new_y < n and not visited[new_x][new_y] and matrix[new_x][new_y] == 0):
            return True
    return False 

def findSurv2(x, y):
    global cnt 
    
    visited[x][y] = True
    cnt += 1
    
    for i in range(4): 
        new_x = x + dx[i] 
        new_y = y + dy[i] 
        
        if(isValid(new_x, new_y)):
            findSurv2(new_x, new_y)

if 0 <= startX < n and 0 <= startY < n and matrix[startX][startY] == 0:
    findSurv2(startX, startY)


print(cnt)