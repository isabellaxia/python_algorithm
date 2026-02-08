"""
Problem: 7992. Recursion - GCD

Description:
    Compute the Greatest Common Divisor (GCD) of two integers 'a' and 'b' 
    using a recursive implementation. 
    The use of recursion is a strict requirement for the code check.

Input Format:
    Two integers a and b (1 <= a, b <= 10000).

Output Format:
    The integer value of gcd(a, b).

Example:
    Input: 999 74
    Output: 37

Technical Constraints:
    - Time Limit: 200ms.
    - Memory Limit: 32000kB.
"""

a, b = map(int, input().split(' '))
def gcd(a, b):
    a, b = abs(a), abs(b)
    if b == 0:
        return a
    else:
        return gcd(b, a % b)
print(gcd(a, b))