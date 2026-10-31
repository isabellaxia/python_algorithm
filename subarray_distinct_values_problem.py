"""
Problem: 13. Subarray Distinct Values [Problem ID: 14295][cite: 16]

Description:
Given an array of n integers, calculate the total number of contiguous 
subarrays that contain at most k distinct values[cite: 16].

Input:
- Line 1: Two space-separated integers 'n' (array size) and 'k' (maximum allowed distinct values)[cite: 16].
- Line 2: 'n' space-separated integers x_1, x_2, ..., x_n representing the array contents[cite: 16].

Output:
- A single integer representing the total number of valid subarrays[cite: 16].

Constraints:
- 1 <= k <= n <= 2 * 10^5[cite: 16]
- 1 <= x_i <= 10^9[cite: 16]
"""

n, k = map(int, input().split())
numbers = list(map(int, input().split()))
counts = {}
distinct = 0
answer = 0
left = 0
for right in range(n):
  rchar = numbers[right]
  if counts.get(rchar, 0) == 0:
    distinct += 1
  counts[rchar] = counts.get(rchar, 0) + 1
  while distinct > k:
    lchar = numbers[left]
    counts[lchar] -= 1
    if counts[lchar] == 0:
      distinct -= 1
    left += 1
  answer += (right - left + 1)
print(answer)