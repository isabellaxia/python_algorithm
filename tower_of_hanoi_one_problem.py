"""
Problem: 12. Tower of Hanoi 1 [ID: 7981]

Description:
    The classic Tower of Hanoi problem involving three towers (A, B, and C) 
    and N disks initially on tower A. The objective is to move all disks 
    to tower C following these rules:
    1. Move only one disk at a time.
    2. A disk can only be placed on top of a larger disk.
    3. Only the top disk of a tower can be moved.
    
    The task is to find the minimum number of moves required to solve 
    the problem for a given N.

Input:
    A positive integer n representing the number of disks (1 <= n <= 10).

Output:
    A positive integer representing the minimum number of steps needed.

Example:
    Input: 2
    Output: 3
    Explanation: 
    - Move disk 1 from A to B
    - Move disk 2 from A to C
    - Move disk 1 from B to C
    Total = 3 moves.

Technical Constraints:
    - Time Limit: 200ms
    - Memory Limit: 32000kB
"""

def tower(n):
  if n == 1:
    return 1
  return 2*tower(n-1)+1
n=int(input())
print(tower(n))