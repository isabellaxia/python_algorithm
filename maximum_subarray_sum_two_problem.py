"""
Problem: 14. Maximum Subarray Sum II [Problem ID: 14099][cite: 17]

Description:
Given an array of n integers, calculate the maximum sum of values in a contiguous 
subarray with a length between a and b, inclusive[cite: 17].

Input:
- Line 1: Three space-separated integers 'n' (array size), 'a' (minimum subarray length), 
  and 'b' (maximum subarray length)[cite: 17].
- Line 2: 'n' space-separated integers x_1, x_2, ..., x_n representing the array values[cite: 17].

Output:
- A single integer representing the maximum subarray sum satisfying the length constraints[cite: 17].

Constraints:
- 1 <= n <= 2 * 10^5[cite: 17]
- 1 <= a <= b <= n[cite: 17]
- -10^9 <= x_i <= 10^9[cite: 17]
"""

from collections import deque 
n, a, b = map(int, input().split())
numbers = list(map(int, input().split()))
prefix_sum = [0] * (n + 1)
for i in range(n):
  prefix_sum[i + 1] = prefix_sum[i] + numbers[i]
max_sum = -float("inf")
queue = deque()
for right in range(a, n + 1):
  left = right - a
  while queue and prefix_sum[queue[-1]] >= prefix_sum[left]:
    queue.pop()
  queue.append(left)
  if queue[0] < right - b:
    queue.popleft()
  current_sum = prefix_sum[right] - prefix_sum[queue[0]]
  if current_sum > max_sum:
    max_sum = current_sum
print(max_sum)