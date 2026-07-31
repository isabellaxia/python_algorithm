"""
================================================================================
PROBLEM: A+B(2) (Multiple Test Cases A+B Sum)
================================================================================
Overview:
  Compute the sum of two integers A and B across multiple test cases read until 
  End-Of-File (EOF).

Key Constraints & Insights:
  - Variable Number of Test Cases: The input contains multiple lines of pairs, 
    so input processing should run in a loop until standard input reaches EOF.
  - Data Range: Values of A and B fit within standard 32-bit signed integer ranges.

Algorithm Strategy:
  1. Input Processing Loop:
     - Continuously read pairs `A` and `B` from `sys.stdin` (or `cin >> A >> B` in C++).
  2. Sum and Output:
     - For each line/pair read, compute `A + B` and print the result immediately.

Complexity:
  - Time:  O(T) where T is the total number of test cases.
  - Space: O(1) auxiliary memory.
================================================================================
"""

from sys import stdin
for line in stdin:
  input = line.split()
  a = int(input[0])
  b = int(input[1])
  print(a + b)