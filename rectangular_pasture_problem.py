"""
Problem: 9. Rectangular Pasture [Problem ID: 15417][cite: 18]

Description:
Farmer John has N cows located on a 2D grid, with all x-coordinates distinct and 
all y-coordinates distinct[cite: 18]. He wants to build an axis-aligned rectangular fence that 
encloses a subset of these cows[cite: 18]. Count the number of distinct subsets of cows that 
can be enclosed in such a rectangular region, including the empty subset[cite: 18].

Input:
- Line 1: An integer 'N' representing the number of cows[cite: 18].
- Next N lines: Two space-separated integers x and y representing the coordinates of a cow[cite: 18].

Output:
- A single integer representing the total number of distinct subsets of cows that can be enclosed[cite: 18].

Constraints:
- 1 <= N <= 2500[cite: 18]
- 0 <= x, y <= 10^9[cite: 18]
- All x-coordinates are distinct, and all y-coordinates are distinct[cite: 18].
"""

n = int(input())
pasture = []
for _ in range(n):
  x, y = map(int, input().split())
  pasture.append([x, y])
pasture.sort(key=lambda pt: pt[0])
for i in range(n):
  pasture[i][0] = i + 1
pasture.sort(key=lambda pt: pt[1])
for i in range(n):
  pasture[i][1] = i + 1
xs = [x for x, y in pasture]
pref = [[0] * (n + 1)]
for x in xs:
  prev = pref[-1]
  pref.append(prev[:x] + [v + 1 for v in prev[x:]])
answer = 1
for i in range(n):
  x1 = xs[i]
  low = pref[i]
  count = 0
  for x2, high in zip(xs[i:], pref[i + 1:]):
    count += 1
    if x2 < x1:
      L = high[x2] - low[x2]
      R = count - (high[x1 - 1] - low[x1 - 1])
    else:
      L = high[x1] - low[x1]
      R = count - (high[x2 - 1] - low[x2 - 1])
    answer += L * R
print(answer)