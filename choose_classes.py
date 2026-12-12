"""
Problem: 11. Choose classes [Problem ID: 9858]

Description:
Given n classes with start time S_i and end time E_i, a student can attend only one class 
at a time and must attend an entire class to receive its benefit. Determine the maximum 
number of non-overlapping classes a student can attend.

Input:
- Line 1: An integer 'n' representing the number of classes.
- Next n lines: Each contains two space-separated integers S_i and E_i representing the start and end time of class i.

Output:
- A single integer representing the maximum number of classes that can be attended.

Constraints:
- n <= 1000
- 0 <= S_i < E_i <= 32767
"""

n = int(input())
classes = []
for _ in range(n):
  s, e = map(int, input().split())
  classes.append((s, e))
classes.sort(key=lambda x: x[1])
count = 0
end = -1
for s, e in classes:
  if s >= end:
    count += 1
    end = e
print(count)