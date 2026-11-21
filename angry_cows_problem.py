"""
Problem: 4. Angry cows [Problem ID: 9255][cite: 18]

Description:
Farmer John has n cowsheds along a line at positions x_i and m cows that attack each other[cite: 18]. 
Place the m cows in distinct cowsheds to maximize the minimum distance between any two cows[cite: 18].

Input:
- Line 1: Two space-separated integers 'n' (number of cowsheds) and 'm' (number of cows)[cite: 18].
- Line 2: 'n' space-separated integers x_i representing the positions of the cowsheds[cite: 18].

Output:
- A single integer representing the maximum possible minimum distance between the closest two cows[cite: 18].

Constraints:
- 2 <= n <= 10^5[cite: 18]
- 0 <= x_i <= 10^9[cite: 18]
- 2 <= m <= n[cite: 18]
"""

n, m = map(int, input().split())
positions = []
for _ in range(n):
  position = int(input())
  positions.append(position)
def check(shed, cow, dist):
    count = 1
    position = shed[0]
    for i in range(1, len(shed)):
        if shed[i] - position >= dist:
            count += 1
            position = shed[i]
            if count >= cow:
                return True
    return False
def binarySearch(shed, cow):
    shed.sort()
    low = 1
    high = shed[-1] - shed[0]
    best = 0
    while low <= high:
        mid = (low + high) // 2
        if check(shed, cow, mid):
            best = mid
            low = mid + 1
        else:
            high = mid - 1
    return best
print(binarySearch(positions, m))