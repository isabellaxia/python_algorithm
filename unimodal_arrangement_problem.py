"""
Problem: 11. unimodal arrangement [ID: 1719]

Description:
    An all-arrangement A[i] of n is considered "unimodal" if there exists an 
    index x such that the sequence strictly increases to a peak at A[x] = n, 
    and then strictly decreases thereafter. 
    Formula: A[1] < A[2] < ... < A[x] > A[x+1] > ... > A[n].
    All numbers from 1 to n must appear exactly once. The goal is to find the 
    total number of such single-maximal permutations for a given n.

Input:
    An integer n, representing the width and maximum number in the array.

Output:
    The total number of unimodal arrays, output as (result mod 1234567).

Example:
    Input: 3
    Output: 4
    Explanation: For n=3, the unimodal arrangements are:
    [1, 2, 3], [3, 2, 1], [1, 3, 2], [2, 3, 1].

Technical Constraints:
    - Data Range: n <= 2,000,000,000
    - Time Limit: 1000ms
    - Memory Limit: 32768kB
"""

n = int(input())
def unimodal(n):
  if n == 1:
    return 1
  if n == 2:
    return 2
  else:
    return pow(2, n-1, 1234567)
print(unimodal(n))