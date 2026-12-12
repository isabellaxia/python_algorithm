"""
Problem: 9. Whac-A-Mole [Problem ID: 1317]

Description:
Given n moles that appear simultaneously at the start of the game, each takes 1 second 
to hit, stays up for a limited duration, and awards a specific point value. Determine 
the maximum total points obtainable by choosing an optimal hitting sequence.

Input:
- Line 1: An integer 'n' representing the number of moles.
- Line 2: 'n' space-separated integers representing the stay duration for each mole.
- Line 3: 'n' space-separated integers representing the point value for hitting each corresponding mole.

Output:
- A single integer representing the maximum possible score.

Constraints:
- 1 <= n <= 100
- Point value <= 100
"""

n = int(input())
time = list(map(int, input().split()))
points = list(map(int, input().split()))
moles = []
for i in range(n):
  moles.append((points[i], time[i]))
moles.sort(reverse=True)
maxtime = max(time) if time else 0
used = [False] * (maxtime + 1)
answer = 0
for pts, t in moles:
  for s in range(t, 0, -1):
    if not used[s]: 
      used[s] = True 
      answer += pts
      break 
print(answer)
