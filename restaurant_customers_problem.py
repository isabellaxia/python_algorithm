"""
Problem: 12. Restaurant Customers [Problem ID: 14076][cite: 19]

Description:
Given the arrival and leaving times of n customers in a restaurant, determine 
the maximum number of customers present in the restaurant at any single moment 
in time[cite: 19]. All arrival and leaving times are guaranteed to be distinct[cite: 19].

Input:
- Line 1: An integer 'n' representing the number of customers[cite: 19].
- Next n lines: Two integers 'a' and 'b' representing the arrival and leaving times 
  of a customer[cite: 19].

Output:
- A single integer representing the maximum number of customers present at any time[cite: 19].

Constraints:
- 1 <= n <= 2 * 10^5[cite: 19]
- 1 <= a < b <= 10^9[cite: 19]
"""

n = int(input())
events = []
for _ in range(n):
    a, b = map(int, input().split())
    events.append((a, 1))
    events.append((b, -1))
events.sort()

max_customers = 0
current_customers = 0

for time, change in events:
    current_customers += change
    if current_customers > max_customers:
        max_customers = current_customers

print(max_customers)