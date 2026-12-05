"""
Problem: 12. Disjoint Set Union [Problem ID: 8214]

Description:
Given N elements initially in their own separate sets, perform M operations. 
Each operation either merges the sets containing two elements or checks whether 
two elements belong to the same set.

Input:
- Line 1: Two integers 'N' (number of elements) and 'M' (number of operations).
- Next M lines: Each line contains three integers Z_i, X_i, and Y_i:
  - If Z_i = 1, merge the sets containing X_i and Y_i.
  - If Z_i = 2, check if X_i and Y_i belong to the same set.

Output:
- For each query with Z_i = 2, output a single line containing "Y" if X_i and Y_i 
  are in the same set, or "N" otherwise.

Constraints:
- Not explicitly specified in the problem statement (standard disjoint-set union operation bounds apply).
"""

n, m = map(int, input().split())
sets = []
for _ in range(m):
  z, x, y = map(int, input().split())
  sets.append((z, x, y))
parent = [-1] * (n + 1)
def find(x):
    if parent[x] < 0:
        return x
    parent[x] = find(parent[x])
    return parent[x]
def unite(a, b):
  ra = find(a)
  rb = find(b)
  if ra == rb:
    return
  if parent[ra] > parent[rb]:
    ra, rb = rb, ra 
  parent[ra] += parent[rb] 
  parent[rb] = ra
for z, x, y in sets:
  if z == 1:
    unite(x, y)
  elif z == 2:
    if find(x) == find(y):
      print("Y")
    else:
      print("N")