"""
================================================================================
PROBLEM: Number sequence
================================================================================
Overview:
  Given a sequence of integers from 1 to N (3 <= N <= 9), insert operators between 
  adjacent digits to form an arithmetic expression that evaluates to zero.

Allowed Operators (in ASCII order):
  1. ' ' (Space / Blank): Concatenates digits together (e.g., "1-2 3" -> 1 - 23).
  2. '+' (Addition): Adds the next concatenated term.
  3. '-' (Subtraction): Subtracts the next concatenated term.

Ordering Requirement:
  - Print all valid expressions in lexicographical order based on ASCII values of 
    the inserted operators: ' ' (ASCII 32) < '+' (ASCII 43) < '-' (ASCII 45).

Algorithm Strategy:
  1. Recursive Backtracking / Depth-First Search (DFS):
     - At each gap between digit `i` and `i + 1` (for `i` from 1 to `N - 1`), 
       try inserting ' ', '+', and '-' in exact ASCII order.
  2. Evaluation:
     - Once an expression string of length 2N - 1 is fully constructed:
       a. Parse the string by ignoring spaces to concatenate digits into numbers.
       b. Evaluate the resulting sequence of '+' and '-' operations from left to right.
  3. Output:
     - If the evaluated total equals 0, print the expression string.

Constraints:
  - 3 <= N <= 9
  - Max states: 3^(N - 1) = 3^8 = 6,561 (Extremely small, instantaneous execution).

Complexity:
  - Time:  O(3^N) — DFS explores 3^(N-1) leaves, evaluating each in O(N) time.
  - Space: O(N) — Recursion depth is bounded by N.
================================================================================
"""

n = int(input())
sequence = [i for i in range(1, n + 1)]
choices = [' ', '+', '-']
current_expr = [1]
def dfs(index):
  global current_sum
  if index == n:
    f = ''.join(map(str, current_expr))
    if eval(f.replace(' ', '')) == 0:
      print(f)
    return
  for a in choices:
    if a == '+':
      current_expr.append('+')
      current_expr.append(sequence[index])
      dfs(index + 1)
      current_expr.pop()
      current_expr.pop()
    elif a == ' ':
      current_expr.append(' ')
      current_expr.append(sequence[index])
      dfs(index + 1)
      current_expr.pop()
      current_expr.pop()
    else:
      current_expr.append('-')
      current_expr.append(sequence[index])
      dfs(index + 1)
      current_expr.pop()
      current_expr.pop()
dfs(1)