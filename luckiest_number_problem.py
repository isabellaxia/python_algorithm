"""
Problem: 11. Luckiest Number (Balanced Lucky Number Generation / BFS)
--------------------------------------------------------------------
Goal:
    Find the smallest "lucky number" greater than or equal to n. 
    A lucky number consists ONLY of the digits 5 and 8, and MUST contain an equal 
    number of 5s and 8s (meaning it must have an even length).

Constraints:
    - 1 <= n <= 1e9

Approach:
    1. Since n <= 10^9, the output lucky number will have at most 10 digits 
       (e.g., 5555588888).
    2. Generate all valid balanced lucky numbers using BFS or Backtracking:
       - Start BFS queue with generated candidates: "5" (count_5=1, count_8=0) 
         and "8" (count_5=0, count_8=1).
       - In each step, append '5' or '8' to construct numbers up to length 10.
       - Filter numbers where length is even and count_5 == count_8.
    3. Collect all generated balanced lucky numbers, sort them in ascending order, 
       and use binary search (`bisect_left`) to find the smallest number >= n.

Complexity:
    - Time Complexity: O(1) or O(total_lucky_numbers) — there are very few valid 
      balanced lucky numbers up to 10 digits (e.g., C(2,1) + C(4,2) + C(6,3) + C(8,4) + C(10,5) = 344), 
      making search nearly instant.
    - Space Complexity: O(1) to store all generated candidates up to 10 digits.
"""

from collections import deque 
n = int(input())
def bfs():
  queue = deque([('5', 1, 0), ('8', 0, 1)])
  while queue:
    current, count_5, count_8 = queue.popleft()
    if count_5 == count_8:
      num = int(current)
      if num >= n:
        print(num)
        return 
    queue.append((current + '5', count_5 + 1, count_8))
    queue.append((current + '8', count_5, count_8 + 1))
bfs()