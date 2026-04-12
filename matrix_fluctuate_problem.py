"""
Problem: 15. Matrix Fluctuate [ID: 9437]

Description:
    A "magical matrix" starts as a single element [1] and undergoes 'n' 
    transformations. In each transformation, every individual element in 
    the current matrix is replaced by a 2x2 sub-matrix based on its value.

Transformation Rules:
    1. If the element is '1', it transforms into:
       1 1
       1 2
    2. If the element is '2', it transforms into:
       2 2
       2 1

Input:
    An integer 'n' per line representing the number of transformations (1 <= n <= 10).

Output:
    The final matrix after 'n' transformations. Elements on the same row should 
    be separated by spaces.

Example (n=1):
    Initial: [1]
    After 1 transformation:
    1 1
    1 2

Technical Constraints:
    - Time Limit: 1000ms
    - Memory Limit: 524288kB
"""

n = int(input())
def matrix(n):
  matrix = [[1]]
  for _ in range(n):
    new = []
    for row in matrix:
      top = []
      bottom = []
      for val in row:
        if val == 1:
          top.extend([1, 1])
          bottom.extend([1, 2])
        else:
          top.extend([2, 2])
          bottom.extend([2, 1])
      new.append(top)
      new.append(bottom)
    matrix = new
  for row in matrix:
    print(*row)
matrix(n)