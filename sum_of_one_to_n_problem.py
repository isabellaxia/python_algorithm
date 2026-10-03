"""
Problem: 13. The sum of 1 to N [Problem ID: 20697][cite: 17]

Description:
Calculate the sum of integers from 1 to N[cite: 17].

Input:
- A single integer N[cite: 17].

Output:
- A single integer representing the sum of all integers from 1 to N[cite: 17].

Constraints:
- 1 <= N <= 2^32 - 1[cite: 17]
"""

n = int(input())
print(n * (n + 1) // 2)