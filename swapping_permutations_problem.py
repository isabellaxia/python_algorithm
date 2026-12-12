"""
Problem: 1. Swapping permutations [Problem ID: 3578]

Description:
Given a permutation P_1, P_2, ..., P_N of numbers from 1 to N and M swappers (x_i, y_i) 
that swap the elements at positions x_i and y_i, you may apply any swapper any number of 
times. Maximize the number of positions i where P_i = i.

Input:
- Line 1: Two integers 'N' and 'M'.
- Line 2: 'N' integers P_1, P_2, ..., P_N representing the initial permutation.
- Next M lines: Each contains two integers x_i and y_i representing a swapper.

Output:
- A single integer representing the maximum number of positions where P_i = i.

Constraints:
- Not explicitly specified in the problem statement.
"""

n, m = map(int, input().split())
p = [0] + list(map(int, input().split()))
swap = []
for _ in range(m):
  x, y = map(int, input().split())
  swap.append((x, y))
parent = list(range(n + 1))
def find(x):
  root = x
  while parent[root] != root:
    root = parent[root]
  while parent[x] != root:
    next = parent[x]
    parent[x] = root
    x = next
  return root
def union(x, y):
  rx = find(x)
  ry = find(y)
  if rx != ry:
    parent[rx] = ry 
for i, j in swap:
  union(i, j)
answer = 0
for i in range(1, n + 1):
  if find(i) == find(p[i]):
    answer += 1
print(answer)