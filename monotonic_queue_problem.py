"""
================================================================================
PROBLEM: 16. Monotonic Queue
================================================================================
Description:
  Given an array, there is a sliding window that moves from the leftmost position 
  to the rightmost position of the array. The size of the window is m, and you 
  can only see m numbers in the window. The window moves one position to the 
  right each time. Find the minimum value in the window at each position.

Input:
  - The input contains two lines.
  - The first line contains two integers n and m, where n represents the size 
    of the array and m represents the size of the window (1 <= n <= 10^6, 1 <= m <= 10^4).
  - The second line contains n integers, representing the values at each position 
    of the array (-10^8 <= each value <= 10^8).

Output:
  - Output one line, from left to right, the minimum value in the window at 
    each position.

Examples:
  Input 1:
    7 3
    3 5 4 6 8 1 2

  Output 1:
    3 4 4 1 1

Examples Explanation:
  Explanation of the sample input:
  - When the window is initially at the first three numbers in the array, which 
    are 3 5 4, the minimum value in the window is 3.
  - When the window moves one position to the right and is at the second to fourth 
    numbers in the array, which are 5 4 6, the minimum value in the window is 4.
  - When the window moves one position to the right and is at the third to fifth 
    numbers in the array, which are 4 6 8, the minimum value in the window is 4.
  - When the window moves one position to the right and is at the fourth to sixth 
    numbers in the array, which are 6 8 1, the minimum value in the window is 1.
  - When the window moves one position to the right and is at the fifth to seventh 
    numbers in the array, which are 8 1 2, the minimum value in the window is 1.

Constraint:
  - 1 <= n <= 10^6
  - 1 <= m <= 10^4
================================================================================
"""

from collections import deque
n, m = map(int, input().split())
array = list(map(int, input().split()))
q = deque()
result = []
for i in range(len(array)):
  if q and q[0] == i - m:
    q.popleft()
  while q and array[q[-1]] >= array[i]:
    q.pop()
  q.append(i)
  if i >= m - 1:
    result.append(array[q[0]])
print(*result)