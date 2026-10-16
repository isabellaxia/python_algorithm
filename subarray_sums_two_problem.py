"""
Problem: 13. Subarray Sums II [Problem ID: 14112][cite: 20]

Description:
Given an array of n integers, count the total number of contiguous subarrays 
whose sum equals a target value x[cite: 20].

Input:
- First line: Two integers 'n' (size of the array) and 'x' (target sum)[cite: 20].
- Second line: 'n' space-separated integers a_1, a_2, ..., a_n representing the array[cite: 20].

Output:
- A single integer representing the number of subarrays having sum x[cite: 20].

Constraints:
- 1 <= n <= 2 * 10^5[cite: 20]
- -10^9 <= x, a_i <= 10^9[cite: 20]
"""

n, x = map(int, input().split())
array = list(map(int, input().split()))
prefix = [0] * len(array)
prefix[0] = array[0]
for i in range(1, len(array)):
  prefix[i] = prefix[i - 1] + array[i]
count = 0
seen = {}
seen[0] = 1
for p in prefix:
    target = p - x
    if target in seen:
        count += seen[target]
    if p in seen:
        seen[p] += 1
    else:
        seen[p] = 1
print(count) 