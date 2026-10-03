"""
Problem: 14. Maximum Subarray Sum [Problem ID: 14098][cite: 18]

Description:
Given an array of n integers, find the maximum sum of values in a contiguous, 
nonempty subarray[cite: 18].

Input:
- Line 1: An integer 'n' representing the size of the array[cite: 18].
- Line 2: 'n' space-separated integers x_1, x_2, ..., x_n representing the array values[cite: 18].

Output:
- A single integer representing the maximum contiguous subarray sum[cite: 18].

Constraints:
- 1 <= n <= 2 * 10^5[cite: 18]
- -10^9 <= x_i <= 10^9[cite: 18]
"""

n = int(input())
array = list(map(int, input().split()))
current_sum = array[0]
max_sum = array[0]
for i in range(1, n):
  current_sum = max(array[i], current_sum + array[i])
  if current_sum > max_sum:
    max_sum = current_sum
print(max_sum)