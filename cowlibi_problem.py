"""
Problem: 15. Cow-libi [Problem ID: 15573][cite: 17]

Description:
Someone has been grazing in Farmer John's G private gardens at specific locations (x, y) 
and times t, and a single cow was responsible for every grazing incident[cite: 17]. 
Each of N cows has provided an alibi with a location and time[cite: 17]. 
A cow is innocent if it is impossible for her to have traveled between all of the grazings 
and her alibi, given that cows travel at a rate of 1 unit distance per unit time[cite: 17]. 
Determine the number of cows with alibis that prove their innocence[cite: 17].

Input:
- Line 1: Two integers 'G' (number of garden grazing incidents) and 'N' (number of cows)[cite: 17].
- Next G lines: Each contains three integers x, y, and t describing the location and time of a grazing[cite: 17].
- Next N lines: Each contains three integers x, y, and t describing the location and time of each cow's alibi[cite: 17].

Output:
- A single integer representing the number of cows whose alibis prove their innocence[cite: 17].

Constraints:
- 1 <= G, N <= 10^5[cite: 17]
- -10^9 <= x, y <= 10^9[cite: 17]
- 0 <= t <= 10^9[cite: 17]
- (For subtasks 2-4: 1 <= G, N <= 10^3, -10^6 <= x, y <= 10^6, 0 <= t <= 10^6)[cite: 17]
"""

from bisect import bisect_left 
g, n = map(int, input().split())
grazing = []
cow = []
for _ in range(g):
  x, y, t = map(int, input().split())
  grazing.append((x, y, t))
for _ in range(n):
  x, y, t = map(int, input().split())
  cow.append((x, y, t))
grazing.sort(key=lambda x: x[2])
grazing_times = [g[2] for g in grazing]
def check(ax, ay, ta):
  idx = bisect_left(grazing_times, ta)
  if idx > 0:
    gx, gy, gt = grazing[idx - 1]
    dist_sq = (ax - gx) ** 2 + (ay - gy) ** 2
    timediff_sq = (ta - gt) ** 2
    if dist_sq > timediff_sq:
      return True 
  if idx < len(grazing):
    gx, gy, gt = grazing[idx]
    dist_sq = (ax - gx) ** 2 + (ay - gy) ** 2
    timediff_sq = (ta - gt) ** 2
    if dist_sq > timediff_sq:
      return True 
  return False 
innocent_count = 0
for ax, ay, ta in cow:
  if check(ax, ay, ta) == True:
    innocent_count += 1
print(innocent_count)