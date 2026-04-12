"""
Problem: 8. Triple Fibonacci [ID: 9655]

Description:
    Similar to the standard Fibonacci sequence, a Triple Fibonacci sequence 
    is defined where each number is the sum of the previous three numbers 
    in the sequence.

Mathematical Definition:
    - f(1) = 1
    - f(2) = 1
    - f(3) = 1
    - f(n) = f(n-1) + f(n-2) + f(n-3) for n > 3

Input:
    A positive integer n, representing the position in the sequence.

Output:
    The value of the n-th Triple Fibonacci number.

Example:
    Input: 5
    Output: 5
    Explanation: 
    f(1)=1, f(2)=1, f(3)=1
    f(4) = 1 + 1 + 1 = 3
    f(5) = 3 + 1 + 1 = 5

Technical Constraints:
    - Time Limit: 1000ms
    - Memory Limit: 524288kB
"""

n = int(input())
def triple(n):
    if memo[n] != -1:
        return memo[n]
    else:
        memo[n] = triple(n-1) + triple(n-2) + triple(n-3)
        return memo[n]
memo = [-1] * (max(n, 3) + 1)
memo[0], memo[1], memo[2], memo[3] = 0, 1, 1, 1
print(triple(n))