"""
Problem: 7. Cow Dance Show [Problem ID: 15297][cite: 16]

Description:
N cows numbered 1 to N perform a dance on a stage that can hold K cows simultaneously[cite: 16]. 
Initially, cows 1 to K dance; whenever a cow finishes its duration d(i), the next cow in line 
immediately takes its place until all cows finish at total time T[cite: 16]. Given an upper bound T_max 
on total time, find the smallest possible stage size K such that T <= T_max[cite: 16].

Input:
- Line 1: Two space-separated integers 'N' (number of cows) and 'T_max' (maximum allowed total time)[cite: 16].
- Next N lines: Each line contains a single integer d(i) representing the dance duration for cow i[cite: 16].

Output:
- A single integer representing the smallest possible value of K such that the show finishes in at most T_max time[cite: 16].

Constraints:
- 1 <= N <= 10,000[cite: 16]
- T_max is an integer <= 1,000,000[cite: 16]
- 1 <= d(i) <= 100,000[cite: 16]
- A valid K <= N is guaranteed to exist[cite: 16]
"""

import heapq 
n, t = map(int, input().split())
durations = []
for _ in range(n):
  d = int(input())
  durations.append(d)
def check(k):
  heap = durations[:k]
  heapq.heapify(heap)
  for i in range(k, n):
    finish = heapq.heappop(heap)
    heapq.heappush(heap, finish + durations[i])
  max_time = max(heap)
  if max_time <= t:
    return True 
  else:
    return False 
def binarySearch():
  low = 1
  high = n 
  best = 0
  while low <= high:
    mid = (low + high) // 2
    if check(mid):
      best = mid 
      high = mid - 1
    else:
      low = mid + 1
  return best 
print(binarySearch())