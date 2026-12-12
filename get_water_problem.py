"""
Problem: 8. Get water [Problem ID: 8100]

Description:
Given n people lining up in front of a faucet where person i takes time T_i to get water, 
determine the sequence of the people in line (1-indexed) that minimizes the average waiting 
time. If T_i values are repeated, preserve their original input order.

Input:
- Line 1: An integer 'n' representing the number of people.
- Line 2: 'n' space-separated integers T_1, T_2, ..., T_n representing the water-fetching time for each person.

Output:
- Line 1: The 1-indexed sequence of people in the optimal order, separated by spaces.
- Line 2: The minimum average waiting time in this sequence, rounded to the nearest hundredth.

Constraints:
- n <= 1000
- T_i <= 10^6 (values may repeat; ties broken by original input order)
"""

n = int(input())
time = list(map(int, input().split()))
output = []
for i in range(n):
  output.append((time[i], i + 1))
output.sort()
order = []
total_wait = 0
current_wait = 0
for t, idx in output: 
  order.append(idx)
  total_wait += current_wait
  current_wait += t
print(*order)
print(f"{total_wait / n:.2f}")