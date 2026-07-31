"""
================================================================================
PROBLEM: 12. I Dislike Injections
================================================================================
Description:
  Children, numbered 1 to n, line up in a queue. When there are at least two 
  people left in the queue, a 'runaway behavior' occurs: when the first person 
  enters the clinic for an injection, the person behind them in the queue runs 
  to the end of the queue. Please input n and output the correct order of injections.

Input:
  - An integer representing the number of people.

Output:
  - The correct order of injections.

Examples:
  Input 1:
    5

  Output 1:
    1 3 5 4 2

Examples Explanation:
  We are given a value n of 5, which means our starting queue is 1 <- 2 <- 3 <- 4 <- 5.
  When we process an injection, the next person in line goes to the end. So, when 
  we pop off 1 from the queue, 2 should be moved to the end. Below is a diagram of...
================================================================================
"""

n = int(input())
from collections import deque
q = deque()
list = []
for i in range(1, n + 1):
  q.append(i)
  
for j in range(n):
  list.append(q.popleft())
  if q:
      q.append(q.popleft())
print(*list)