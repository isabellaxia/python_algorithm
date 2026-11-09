"""
Problem: 13. Mice and holes [Problem ID: 7310][cite: 17]

Description:
In a 1D world, there are n mice and m holes, where each mouse can only move to the left[cite: 17]. 
Each hole can accommodate at most one mouse, and it is guaranteed that there are enough holes, 
hole positions do not overlap, and every mouse has at least one valid hole it can enter[cite: 17]. 
Find the minimum total travel distance for all mice to enter the holes[cite: 17].

Input:
- Line 1: Two integers 'n' (number of mice) and 'm' (number of holes)[cite: 17].
- Line 2: 'n' positive integers representing the positions of the mice[cite: 17].
- Line 3: 'm' positive integers representing the positions of the holes[cite: 17].

Output:
- A single integer representing the minimum total distance for all mice to enter the holes[cite: 17].

Constraints:
- n <= 300,000[cite: 17]
- n <= m <= 500,000[cite: 17]
- Mouse positions p and hole positions q are positive integers <= 10^9[cite: 17]
"""

n, m = map(int, input().split())
mouse = list(map(int, input().split()))
hole = list(map(int, input().split()))
answer = []
i = n - 1
j = m - 1
total_distance = 0
while i >= 0:
  while j >= 0 and hole[j] > mouse[i]:
    j -= 1
  total_distance += (mouse[i] - hole[j])
  i -= 1
  j -= 1
print(total_distance)