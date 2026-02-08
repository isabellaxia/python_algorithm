"""
Problem: 1168. Print Yang Hui Triangle

Description:
    Print the Yang Hui triangle (Pascal's Triangle) for a given number of rows.

Formatting Rules:
    - The number of rows is less than 14.
    - Each digital output must occupy exactly 4 grids (characters).
    - The first number of the last row must also occupy 4 grids.

Technical Specs:
    - Sample Input: 4.
    - Sample Output: 
        1
        1 1
        1 2 1
        1 3 3 1
    - Limits: 1000ms, 65536kB memory.
"""

n = int(input())
def triangle(n):
  lst = []
  if n == 1:
    lst.append([n])
    return lst
  else:
    lst1 = triangle(n - 1)
    lst2 = lst1[-1]
    lst3 = [lst2[0]]
    for i in range(len(lst2)):
        if i < len(lst2) - 1:
            lst3.append(lst2[i] + lst2[i + 1])
    lst3.append(lst2[-1])
    lst.extend(lst1)
    lst.append(lst3)
    return lst
for l in triangle(n):
    for k in l:
        print(f"   {k}", end='    ')
    print()