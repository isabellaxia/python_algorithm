"""
Problem: 15. Sleepy Cow Herding [Problem ID: 15381][cite: 15]

Description:
Farmer John has N cows situated at distinct integer locations on a 1D number line[cite: 15]. 
He wants to move them so they occupy N consecutive locations[cite: 15]. In a single move, he 
can pick an endpoint cow (a cow at the minimum or maximum position) and move her to 
any unoccupied interior location such that she is no longer an endpoint[cite: 15]. Determine 
both the minimum and maximum number of moves required to group all cows into consecutive locations[cite: 15].

Input:
- Line 1: An integer 'N' representing the number of cows[cite: 15].
- Next N lines: A single integer per line representing the initial location of each cow[cite: 15].

Output:
- Line 1: An integer representing the minimum number of moves[cite: 15].
- Line 2: An integer representing the maximum number of moves[cite: 15].

Constraints:
- 3 <= N <= 10^5[cite: 15]
- 1 <= Location of each cow <= 10^9[cite: 15]
"""

n = int(input())
cows = sorted([int(input()) for _ in range(n)])
if cows[-1] - cows[0] == n - 1:
  min_moves = 0
elif (cows[n - 2] - cows[0] == n - 2 and cows[n - 1] - cows[n - 2] > 2) or (cows[n - 1] - cows[1] == n - 2 and cows[1] - cows[0] > 2):
  min_moves = 2 
elif cows[n - 2] - cows[0] == n - 2 or cows[n - 1] - cows[1] == n - 2:
  min_moves = 1
else:
  min_moves = n
  left = 0
  for right in range(n):
    while cows[right] - cows[left] >= n:
      left += 1
    min_moves = min(min_moves, n - (right - left + 1))
total = (cows[-1] - cows[0] + 1) - n
leftgap = cows[1] - cows[0] - 1
rightgap = cows[-1] - cows[n - 2] - 1
max_moves = total - min(leftgap, rightgap)
print(min_moves)
print(max_moves)