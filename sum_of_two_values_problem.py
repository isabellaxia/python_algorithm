"""
================================================================================
PROBLEM: 13. Sum of Two Values
================================================================================
Description:
  You are given an array of n integers, and your task is to find two values (at 
  distinct positions) whose sum is x.

Input:
  - The first input line has two integers n and x: the array size and the target sum.
  - The second line has n integers a_1, a_2, ..., a_n: the array values.

Output:
  - Print two integers: the positions of the values.
  - If there are several solutions, you may print any of them.
  - If there are no solutions, print IMPOSSIBLE.

Examples:
  Input 1:
    4 8
    2 7 5 1

  Output 1:
    2 4
================================================================================
"""

n, x = map(int, input().split())
integers = list(map(int, input().split()))
dictionary = {}
found = False
for i in range(n):
  num = integers[i]
  complement = x - num
  if complement in dictionary:
    print(min(dictionary[complement], i) + 1, max(dictionary[complement], i) + 1)
    found = True
    break
  dictionary[num] = i
if not found:
    print("IMPOSSIBLE")