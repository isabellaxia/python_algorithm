"""
Problem: 2. Angry Cows [Problem ID: 15249]

Description:
Given N hay bales at distinct integer positions x_1, x_2, ..., x_N on a number line, 
launch up to K cows with identical blast power R. A cow landing at position x destroys 
all hay bales within the range [x - R, x + R]. Determine the minimum integer value of R 
required to detonate every hay bale.

Input:
- Line 1: Two integers 'N' (number of hay bales) and 'K' (number of available cows).
- Next N lines: Each contains a single integer x_i representing the position of a hay bale.

Output:
- A single integer representing the minimum power R needed to detonate all hay bales.

Constraints:
- 1 <= N <= 50,000
- 1 <= K <= 10
- 0 <= x_i <= 1,000,000,000
"""

n, k = map(int, input().split())
positions = []
for _ in range(n):
  x = int(input())
  positions.append(x)
positions.sort()
def binary():
  low = 0
  high = positions[-1] - positions[0]
  while low < high:
    mid = (low + high) // 2
    if can_cover(mid):
      high = mid 
    else:
      low = mid + 1
  return low
def can_cover(r):
  cows = 1
  limit = positions[0] + 2 * r 
  for pos in positions:
    if pos > limit:
      cows += 1
      limit = pos + 2 * r 
  return cows <= k
print(binary())