"""
Problem: 2. Rule-seeking IV [ID: 8310]

Description:
    Analyze the provided sequence to identify the underlying pattern and output 
    the first 'n' items. 
    The sequence is: 1, 1, 1, 2, 3, 4, 6, 9, 13, 19, ...

Pattern Analysis:
    - This is the Narayana's cows sequence.
    - Base cases: a(1) = 1, a(2) = 1, a(3) = 1.
    - Recurrence relation: a(i) = a(i-1) + a(i-3) for i > 3.

Input:
    An integer n (3 <= n <= 50).

Output:
    n integers separated by spaces, representing the first n items of 
    the sequence.

Example:
    Input: 2 (Note: though the constraint says n >= 3, the sample shows n=2)
    Output: 1 1

Technical Constraints:
    - Time Limit: 200ms.
    - Memory Limit: 32000kB.
"""

n = int(input())
memo = {1: 1, 2: 1, 3: 1, 4: 2}
def rule(n):
  if n in memo:
      return memo[n]
  memo[n] = rule(n - 4) + rule(n - 3) + rule(n - 2)
  return memo[n]
print(*(rule(i) for i in range(1, n+1)))