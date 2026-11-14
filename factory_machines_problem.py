"""
Problem: 14. Factory Machines [Problem ID: 14077][cite: 16]

Description:
A factory has n machines that can work simultaneously to make a total of t products[cite: 16]. 
For each machine, the number of seconds required to make a single product is known[cite: 16]. 
Determine the shortest time needed to make t products[cite: 16].

Input:
- Line 1: Two integers 'n' (number of machines) and 't' (total products to make)[cite: 16].
- Line 2: 'n' integers k_1, k_2, ..., k_n representing the time needed to make a product using each machine[cite: 16].

Output:
- A single integer representing the minimum time needed to make t products[cite: 16].

Constraints:
- 1 <= n <= 2 * 10^5[cite: 16]
- 1 <= t <= 10^9[cite: 16]
- 1 <= k_i <= 10^9[cite: 16]
"""

n, t = map(int, input().split())
time = list(map(int, input().split()))
low = 1
high = max(time) * t
product = 0
while low <= high:
  product = 0
  mid = (low + high) // 2
  for k in time:
    product += mid // k
  if product >= t:
    high = mid - 1
  else:
    low = mid + 1
print(low)