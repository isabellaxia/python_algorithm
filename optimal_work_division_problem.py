"""
================================================================================
PROBLEM: Optimal work division (easy)
================================================================================
Description:
  Suppose there are n tasks that can be finished by k machines (which can work at 
  the same time). It takes t_i time to finish the task i. Please design a program 
  which gives the optimal work division to finish work in the least time. Once a 
  certain machine starts to do task i, you can not change the machine.

Input:
  - First line: two integers n and k.
  - Second line: n positive integers representing the time to finish those n tasks.

Output:
  - The minimum time it takes to finish all the tasks.

Constraints:
  - n <= 10
  - k <= 5
================================================================================
"""

n, k = map(int, input().split())
times = list(map(int, input().split()))
machine_loads = [0] * k
min_time = 9999999999999
def dfs(index):
  global min_time
  if index == n:
    min_time = min(min_time, max(machine_loads))
    return
  for i in range(k):
    if machine_loads[i] + times[index] >= min_time:
      continue
    machine_loads[i] += times[index]
    dfs(index + 1)
    machine_loads[i] -= times[index]
dfs(0)
print(min_time)