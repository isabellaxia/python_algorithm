"""
Problem: 5. Social Distancing [Problem ID: 15453][cite: 19]

Description:
Farmer John's N cows want to locate themselves at distinct integer points covered by 
grass across M mutually-disjoint intervals on a 1D number line, maximizing the 
distance D between the closest pair of cows[cite: 19]. Determine the largest possible value of D[cite: 19].

Input:
- Line 1: Two space-separated integers 'N' (number of cows) and 'M' (number of grass intervals)[cite: 19].
- Next M lines: Each contains two space-separated integers 'a' and 'b' describing the 
  endpoints of a grass interval (standing on an endpoint counts as standing on grass)[cite: 19].

Output:
- A single integer representing the largest possible value of D[cite: 19].

Constraints:
- 2 <= N <= 10^5[cite: 19]
- 1 <= M <= 10^5[cite: 19]
- 0 <= a <= b <= 10^18[cite: 19]
- No two intervals overlap or touch at their endpoints[cite: 19].
- A solution with D > 0 is guaranteed to exist[cite: 19].
"""

n, m = map(int, input().split())
intervals = []
for _ in range(m):
  a, b = map(int, input().split())
  intervals.append((a, b))
def check(intervals, cow, dist):
    count = 1
    last_position = intervals[0][0]
    for start, end in intervals:
        current = max(start, last_position + dist)
        while current <= end:
            count += 1
            last_position = current
            if count >= cow:
                return True
            current = last_position + dist
    return count >= cow
def binarySearch(intervals, cow):
    intervals.sort()
    low = 1
    high = intervals[-1][1] - intervals[0][0]
    best = 0
    while low <= high:
        mid = (low + high) // 2
        if check(intervals, cow, mid):
            best = mid
            low = mid + 1
        else:
            high = mid - 1
    return best
print(binarySearch(intervals, n))