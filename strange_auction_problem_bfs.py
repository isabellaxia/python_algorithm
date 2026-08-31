"""
Problem: 13. Strange Auction (Dynamic Programming / Memoization)
-----------------------------------------------------------------
Goal:
    Count the total number of distinct ways a price can drop from a starting 
    value `w` down to a target value `p` by repeatedly subtracting either `a` or `b`.

Complexity:
    - Time Complexity: O(w - p) — each state from p to w is computed once.
    - Space Complexity: O(w) — to store the memoization array/table.
"""

import sys
sys.setrecursionlimit(10 ** 6)
def stepMemo(x):
    if x < 0:
      return 0
    if memo[x] != -1:
      return memo[x]
    memo[x] = stepMemo(x - a) + stepMemo(x - b)
    return memo[x]
w, p = map(int, input().split())
a, b = map(int, input().split())
memo = [0 if i < p else 1 if i == p else -1 for i in range(w + 1)]
print(stepMemo(w))