"""
Problem: 14. Diamond Collector [Problem ID: 15253]

Description:
Bessie has collected N diamonds of varying sizes and wants to display a subset 
of them in a display case. To ensure all displayed diamonds are relatively similar in 
size, no two diamonds in the case can have sizes that differ by more than K. 
Determine the maximum number of diamonds Bessie can display together.

Input:
- Line 1: Two space-separated integers 'N' (number of diamonds) and 'K' (maximum allowed 
  size difference).
- Next N lines: A single integer per line representing the size of each diamond.

Output:
- A single integer representing the maximum number of diamonds that can be displayed.

Constraints:
- 1 <= N <= 1000
- 0 <= K <= 10,000
- Diamond sizes are positive integers not exceeding 10,000.
"""

n, k = map(int, input().split())
array1 = [int(input()) for _ in range(n)]
array = sorted(array1)
max_diamonds = 0
right = 0
for left in range(n):
    while right < n and array[right] - array[left] <= k:
        right += 1
    max_diamonds = max(max_diamonds, right - left)
print(max_diamonds)