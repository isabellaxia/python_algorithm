"""
================================================================================
PROBLEM: 12. Distinct Numbers
================================================================================
Description:
  You are given a list of n integers, and your task is to calculate the number of 
  distinct values in the list.

Input:
  - The first input line has an integer n: the number of values.
  - The second line has n integers x_1, x_2, ..., x_n.

Output:
  - Print one integer: the number of distinct values.

Sample Input:
  5
  2 3 2 2 3

Sample Output:
  2
================================================================================
"""

n = int(input())
numbers = map(int, input().split())
num = set(numbers)
print(len(num))