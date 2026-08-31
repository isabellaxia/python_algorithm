"""
Problem: 15. Number Sequence (BFS - Summary)
--------------------------------------------
Goal:
    Generate all valid expressions built from digits 1 to N using ' ', '+', and '-' 
    that evaluate to 0, outputting them in ASCII order (' ' < '+' < '-').

Complexity:
    - Time Complexity: O(3^(N-1)) — max 3^8 = 6,561 states for N = 9.
    - Space Complexity: O(3^(N-1)) — for queue storage in BFS traversal.
"""

from collections import deque 
n = int(input())
def evaluate(expr):
  clean_expr = ''
  i = 0
  while i < len(expr):
    if expr[i] == ' ':
      i += 1
      continue 
    clean_expr += expr[i]
    i += 1
  total = 0
  current_num = 0
  sign = 1
  for char in clean_expr:
    if char.isdigit():
      current_num = current_num * 10 + int(char)
    else:
      total += sign * current_num
      current_num = 0
      sign = 1 if char == '+' else -1
  total += sign * current_num 
  return total 
def bfs():
  queue = deque(['1'])
  while queue:
    expr = queue.popleft()
    if len(expr.replace('+', '').replace('-', '').replace(' ', '')) == n:
      if evaluate(expr) == 0:
        print(expr)
      continue
    next_num = len(expr.replace('+', '').replace('-', '').replace(' ', '')) + 1
    queue.append(expr + ' ' + str(next_num))
    queue.append(expr + '+' + str(next_num))
    queue.append(expr + '-' + str(next_num))
bfs()