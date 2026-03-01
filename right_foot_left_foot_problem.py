"""
Module for solving the 'Right Foot Left Foot' staircase problem.

Problem Summary:
----------------
Determine the number of distinct ways to climb a staircase with n steps 
under specific movement constraints.

Movement Rules:
---------------
* **Single Step:** There are two ways to climb a single step (either starting 
  with your right foot or your left foot).
* **Double Step:** There is only one way to climb two steps at once, as the 
  left foot is not strong enough to skip a step.

Recursive Logic:
----------------
To reach step n, one must arrive from either one step or two steps below.
1. From step (n-1): Reached by taking a 1-step move. Since there are 2 ways 
   to take a single step, this contributes 2 * f(n-1) to the total.
2. From step (n-2): Reached by taking a 2-step move. Since there is only 
   1 way to skip a step, this contributes 1 * f(n-2) to the total.

Recurrence Relation:
$f(n) = 2 * f(n-1) + f(n-2)$

Base Cases:
* f(0) = 1 (One way to be at the start)
* f(1) = 2 (Two ways: Right foot or Left foot)
* f(2) = 5 (Calculated as 2*f(1) + f(0) = 2*2 + 1)

Constraints:
------------
* n: 1 <= n <= 100
* Modulo: 998244353
* Time Limit: 1000ms
* Memory Limit: 64MB
"""

import sys
sys.setrecursionlimit(10 ** 6)
def stepMemo(x):
    if memo[x] != -1:
        return memo[x]
    else:
        memo[x] = (2 * stepMemo(x-1) + stepMemo(x-2)) % 998244353
        return memo[x]
n = int(input())
memo = [-1 for _ in range(n + 1)]
memo[0], memo[1] = 1, 2
print(stepMemo(n))