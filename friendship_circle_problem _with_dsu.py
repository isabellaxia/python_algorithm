"""
Problem: 13. Friendship Circle [Problem ID: 9561]

Description:
Given n students in a class and an n by n matrix M where M[i][j] = 1 indicates a direct 
friendship between student i and student j, determine the total number of social circles. 
Friendship is transitive, so a social circle consists of a connected group of friends 
(directly or indirectly).

Input:
- Line 1: An integer 'n' representing the number of students.
- Next n lines: Each line contains 'n' space-separated integers (0 or 1) representing row i of matrix M.

Output:
- A single integer representing the total number of social circles.

Constraints:
- 1 <= n <= 200
"""

n = int(input())
matrix = []
for _ in range(n):
  row = list(map(int, input().split()))
  matrix.append(row)
parent = [-1] * n 
def find(x):
    if parent[x] < 0:
        return x
    parent[x] = find(parent[x])
    return parent[x]
def unite(a, b):
  ra = find(a)
  rb = find(b)
  if ra == rb:
    return  False 
  if parent[ra] > parent[rb]:
    ra, rb = rb, ra 
  parent[ra] += parent[rb] 
  parent[rb] = ra
  return True 
count = n
for i in range(n):
  for j in range(n):
    if matrix[i][j] == 1:
      if unite(i, j):
        count -= 1
print(count)