"""
Problem: 12. Matrix Neighbor Sum [ID: 20448]

Description:
    Given an n x m matrix of integers, calculate a new matrix where each 
    cell contains the sum of its neighbors in the four cardinal 
    directions: up, down, left, and right.

Rules:
    1. Neighbors are defined as cells immediately adjacent in the four 
       cardinal directions.
    2. If a neighbor does not exist (i.e., the cell is on the boundary), 
       it contributes 0 to the sum.

Input:
    - The first line contains two integers: n (rows) and m (columns).
    - The next n lines each contain m integers representing the matrix 
      elements.

Output:
    A matrix of the same dimensions (n x m) where each entry is the 
    neighbor sum of the corresponding input cell.

Constraints:
    - 1 <= n, m <= 100.
    - Time Limit: 1000ms.
    - Memory Limit: 524288kB.

Example (3x3 Matrix):
    Input:
    1 2 3
    4 5 6
    7 8 9
    
    Output:
    6  9  8
    13 20 17
    12 21 14
    
    Explanation for top-left cell (1): Neighbors are 2 (right) and 4 (down). 
    Sum = 2 + 4 = 6.
"""

n, m = map(int, input().split())
matrix = []
for _ in range(n):
    matrix.append(list(map(int, input().split())))
for r in range(n):
    row = []
    for c in range(m):
        total = 0
        if r > 0:
            total += matrix[r-1][c]
        if r < n - 1:
            total += matrix[r+1][c]
        if c > 0:
            total += matrix[r][c-1]
        if c < m - 1:
            total += matrix [r][c+1]
        row.append(total)
    print(*(row))