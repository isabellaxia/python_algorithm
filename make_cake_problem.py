"""
Problem: 3687. Make Cake

Summary:
    Calculate the total number of unique cake shapes (sequences of layer areas) 
    that can be built starting from a fixed bottom layer area 'n'.

Rules:
    1. The base layer has a fixed area 'n'.
    2. Every layer must have an integer area.
    3. For any layer with area 'A', the layer directly above it must have an 
       area 'B' such that: B <= floor(2/3 * A).
    4. A cake can have one or more layers.

Input:
    n (int): The area of the bottom layer (1 <= n <= 5000).

Output:
    The total number of valid cake configurations. 
    Note: For Python, results must be modulo 2^63 to avoid overflow.

Example (n=4):
    Possible shapes:
    - (4)
    - (4, 1)
    - (4, 2)
    - (4, 2, 1)
    Total: 4

Algorithm Hint:
    This problem can be solved using Dynamic Programming. Let DP[i] be the 
    number of ways to stack a cake starting with a base of area 'i'. 
    The value DP[i] = 1 + sum(DP[j]) for all 1 <= j <= floor(2/3 * i).
"""

n = int(input())
def cake(n):
  lst = [1]
  for x in range(1, n + 1):
    maximum = x * 2 // 3
    count = 1
    for y in range(1, maximum + 1):
      count += lst[y]
    lst.append(count)
  return lst