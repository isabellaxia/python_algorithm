"""
Module for solving the 'Strange Auction' price drop problem.

Problem Summary:
----------------
Calculate the total number of unique sequences of price drops that 
reduce a starting price 'w' to a specific target value 'p'.

Logic:
------
* **Mechanism**: If no one bids, the price drops by either value 'a' 
  or value 'b'.
* **Goal**: Find every combination and order of drops 'a' and 'b' 
  that results in the price hitting exactly 'p'.
* **Recurrence Relation**:
    Let f(x) be the number of ways to reach 'p' from price 'x'.
    f(curr) = f(curr - a) + f(curr - b).
* **Base Cases**:
    - If current_price == p: return 1 (The target price is reached).
    - If current_price < p: return 0 (The price dropped below the target).

Constraints:
------------
* Prices: 1 <= w, p <= 10^6.
* Drop values: 2 <= a, b <= 10000; a != b.
* Time Limit: 1000ms.
* Memory Limit: 512MB.

Example:
--------
Input: w=10, p=3, a=2, b=3
- Sequence 1: 10 -> 8 -> 6 -> 3 (Drops: 2, 2, 3).
- Sequence 2: 10 -> 8 -> 5 -> 3 (Drops: 2, 3, 2).
- Sequence 3: 10 -> 7 -> 5 -> 3 (Drops: 3, 2, 2).
Output: 3.
"""

import sys
sys.setrecursionlimit(10 ** 6)
def stepMemo(x):
    if memo[x] != -1:
      return memo[x]
    else:
        memo[x] = stepMemo(x-a) + stepMemo(x-b)
        return memo[x]
w, p = map(int, input().split())
a, b = map(int, input().split())
memo = [0 if i < p else 1 if i == p else -1 for i in range(w + 1)]
print(stepMemo(w))