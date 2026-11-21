"""
Problem: 6. Divide array into segments [Problem ID: 9253][cite: 20]

Description:
Given an array A of N integers, divide it into M contiguous segments such that the maximum segment sum is minimized[cite: 20].

Input:
- Line 1: Two positive integers 'N' (array size) and 'M' (number of segments)[cite: 20].
- Line 2: 'N' space-separated non-negative integers A_i representing the array elements[cite: 20].

Output:
- A single integer representing the minimized maximum sum of the segments[cite: 20].

Constraints:
- M <= N <= 10^5[cite: 20]
- 0 <= A_i <= 10^6[cite: 20]
- The sum of A_i <= 10^18[cite: 20]
"""

n, m = map(int, input().split())
array = list(map(int, input().split()))
def check(mid):
  segments = 1
  current_sum = 0
  for num in array:
    if (current_sum + num) > mid:
      segments += 1
      current_sum = num 
    else:
      current_sum += num
  return segments <= m 
def binarySearch():
  low = max(array)
  high = sum(array)
  best = high 
  while low <= high:
      mid = (low + high) // 2
      if check(mid):
          best = mid
          high = mid - 1
      else:
          low = mid + 1
  return best
print(binarySearch())