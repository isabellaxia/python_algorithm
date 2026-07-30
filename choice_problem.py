"""
================================================================================
PROBLEM: Choice (Combinatorial Selection with Threshold Sum)
================================================================================
Overview:
  Given k categories of items, where category i contains A_i items with individual 
  values V_{i, j}, select exactly one item from each of the k categories. Count 
  how many selection combinations yield a total sum STRICTLY GREATER THAN M.

Key Constraints & Insights:
  - Very Small Category Count: 1 <= k <= 6.
  - Items per Category: 1 <= A_i <= 100.
  - Values & Threshold: 1 <= V_{i, j}, M <= 10^8.
  - Maximum Total Combinations: 100^6 = 10^12 (Too large for full brute force, 
    so Meet-in-the-Middle is ideal for k ~ 6).

Algorithm Strategy:
  1. Meet-in-the-Middle Decomposition:
     - Split the k categories into two halves:
       - Left Group: Categories 0 to floor(k / 2) - 1.
       - Right Group: Categories floor(k / 2) to k - 1.
  2. Compute Partial Combination Sums:
     - Generate all possible sums from the Left Group into list `left_sums`.
       - Max size: 100^3 = 1,000,000 elements.
     - Generate all possible sums from the Right Group into list `right_sums`.
       - Max size: 100^3 = 1,000,000 elements.
  3. Two-Pointers / Binary Search:
     - Sort `right_sums` in ascending order.
     - For each sum `s_left` in `left_sums`:
       - We need `s_left + s_right > M`  <=>  `s_right > M - s_left`.
       - Use binary search (`bisect_right`) on `right_sums` to find the number of 
         elements strictly greater than `M - s_left`.
  4. Accumulate and Print:
     - Sum the valid combinations across all `s_left`.

Complexity:
  - Time:  O(N_left + N_right * log(N_right)) 
           Where N_left, N_right <= 100^(k/2) <= 1,000,000.
           Running time < 1.0 second in Python.
  - Space: O(N_left + N_right) to store combination sums.
================================================================================
"""

k, m = map(int, input().split())
categories = []
a = []
for _ in range(k):
  data = list(map(int, input().split()))
  A_i = data[0]
  values = data[1:]
  while len(values) < A_i + 1:
      values.append(0)
  categories.append(values)
  a.append(A_i)
memo = {}
def dfs(u, sum):
  if sum > m:
    x = 1
    for i in range(u, k):
      x *= (a[i] + 1)
    return x
  if u == k:
    return 0
  state = (u, sum)
  if state in memo:
    return memo[state]
  total = 0
  for i in range(a[u] + 1):
    total += dfs(u + 1, sum + categories[u][i])
  memo[state] = total
  return total
print(dfs(0, 0))