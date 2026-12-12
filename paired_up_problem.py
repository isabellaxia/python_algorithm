"""
Problem: 3. Paired Up [Problem ID: 15309]

Description:
Farmer John has M cows (M even) partitioned into M/2 pairs milked simultaneously in separate stalls. 
Pairing cows with milk outputs A and B takes A + B units of time. Given N groups of x cows each 
with milk output y (sum of x is M), find the minimum possible total time needed to milk all cows 
under an optimal pairing.

Input:
- Line 1: A single integer 'N' (number of cow groups).
- Next N lines: Each contains two integers 'x' (number of cows in the group) and 'y' (milk output of each cow in the group).

Output:
- A single integer representing the minimum amount of time needed to milk all cows.

Constraints:
- 1 <= N <= 100,000
- M <= 1,000,000,000 (M is even, where M is the sum of x)
- 1 <= y <= 1,000,000,000
"""

n = int(input())
milk = []
for _ in range(n):
  x, y = map(int, input().split())
  milk.append([y, x])
milk.sort() 
answer = 0
left = 0
right = n - 1
while left <= right:
  y1, c1 = milk[left]
  y2, c2 = milk[right]
  if left == right:
    answer = max(answer, 2 * y1)
    break 
  else:
    paired = min(c1, c2)
    answer = max(answer, y1 + y2)
    milk[left][1] -= paired 
    milk[right][1] -= paired 
    if milk[left][1] == 0:
      left += 1
    if milk[right][1] == 0:
      right -= 1
print(answer)