"""
Problem: 14. Road Construction [Problem ID: 14126]

Description:
There are n cities numbered 1 to n with no roads initially, and m new roads are constructed 
one by one between distinct cities a and b. A cluster is a connected group of cities 
reachable from one another via constructed roads. After each road is added, find the 
number of clusters and the size of the largest cluster.

Input:
- Line 1: Two integers 'n' (number of cities) and 'm' (number of roads).
- Next m lines: Each contains two integers 'a' and 'b' representing a new road between city a and city b.

Output:
- Print m lines, each containing two space-separated integers: the number of clusters and 
  the size of the largest cluster after building the corresponding road.

Constraints:
- 1 <= n <= 10^5
- 1 <= m <= 2 * 10^5
- 1 <= a, b <= n
"""

n, m = map(int, input().split())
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
  return True 
num_clusters = n 
max_cluster_size = 1
for a, b in roads:
  if unite(a, b):
    num_clusters -= 1
  max_cluster_size = max(max_cluster_size, -parent[find(a)])
  print(num_clusters, max_cluster_size)