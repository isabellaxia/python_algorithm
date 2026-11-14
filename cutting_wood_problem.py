"""
Problem: 12. Cutting Wood [Problem ID: 8466]

Description:
Bob needs to collect a total of at least m meters of wood using a logging machine set to height h[cite: 19]. 
Any portion of a tree strictly higher than h falls down and is collected[cite: 19]. 
Bob wants to minimize the wood cut by setting the saw blade as high as possible while 
still gathering at least m meters of wood[cite: 19]. Find the maximum integer height h[cite: 19].

Input:
- Line 1: Two integers 'n' (number of trees) and 'm' (required meters of wood)[cite: 19].
- Line 2: 'n' integers describing the height of each tree[cite: 19].

Output:
- A single integer indicating the highest possible height of the saw blade[cite: 19].

Constraints:
- 1 <= n <= 10^6[cite: 19]
- 1 <= m <= 2 * 10^9[cite: 19]
- Tree heights <= 10^9[cite: 19]
- The sum of all tree heights is guaranteed to be greater than m[cite: 19]
"""

n, m = map(int, input().split())
height = list(map(int, input().split()))
def check(logs, minPieces, currLength):
    total = 0
    for i in logs:
        if i > currLength:
            total = total + (i - currLength)
    return total >= minPieces
def maxLog(logs, minPieces):
    low = 0
    high = max(logs)
    ans = 0
    while low <= high:
        mid = (low + high) // 2
        if check(logs, minPieces, mid):
            ans = mid       
            low = mid + 1   
        else:
            high = mid - 1  
    return ans
print(maxLog(height, m))