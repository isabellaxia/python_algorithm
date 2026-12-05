"""
Problem: 15. Fence Planning [Problem ID: 8483]

Description:
Farmer John has N cows at distinct 2D coordinates (x, y) and M pairs of cows that moo 
at each other, forming connected "moo networks." Build a rectangular fence with edges 
parallel to the x and y axes that completely encloses at least one moo network (cows on 
the boundary count as enclosed). Determine the smallest possible perimeter of such a fence 
(zero width or zero height is allowed).

Input:
- Line 1: Two integers 'N' (number of cows) and 'M' (number of moo connections).
- Next N lines: Each contains two non-negative integers x and y representing a cow's coordinates.
- Next M lines: Each contains two integers a and b representing a moo connection between cows a and b.

Output:
- A single integer representing the smallest possible perimeter of a valid fence.

Constraints:
- 2 <= N <= 10^5
- 1 <= M < 10^5
- 0 <= x, y <= 10^8
- Every cow has at least one moo connection, and no connection is repeated in the input.
"""

n, m = map(int, input().split())
cows = [(0, 0)]
for _ in range(n):
  x, y = map(int, input().split())
  cows.append((x, y))
roads = []
for _ in range(m):
  a, b = map(int, input().split())
  roads.append((a, b))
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
    return  False 
  if parent[ra] > parent[rb]:
    ra, rb = rb, ra 
  parent[ra] += parent[rb] 
  parent[rb] = ra
  min_x[ra] = min(min_x[ra], min_x[rb])
  max_x[ra] = max(max_x[ra], max_x[rb])
  min_y[ra] = min(min_y[ra], min_y[rb])
  max_y[ra] = max(max_y[ra], max_y[rb])
  return True 

min_x = [cows[i][0] for i in range(n + 1)]
max_x = [cows[i][0] for i in range(n + 1)]
min_y = [cows[i][1] for i in range(n + 1)]
max_y = [cows[i][1] for i in range(n + 1)]

for a, b in roads: 
  unite(a, b)
min_perimeter = float('inf')
for i in range(1, n + 1):
  if parent[i] < 0:
    width = max_x[i] - min_x[i]
    height = max_y[i] - min_y[i]
    perimeter = 2 * (width + height)
    min_perimeter = min(min_perimeter, perimeter)
print(min_perimeter)