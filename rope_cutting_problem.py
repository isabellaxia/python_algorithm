"""
Problem: 13. Rope Cutting [Problem ID: 3579][cite: 16]

Description:
Given N ropes with lengths L_i, find the maximum possible length for each of K ropes 
that can be cut from them[cite: 16]. Round the answer down or to the nearest hundredth as specified (e.g., 1.357785 outputs 1.35)[cite: 16].

Input:
- Line 1: Two integers 'N' (number of available ropes) and 'K' (number of target ropes to cut)[cite: 16].
- Line 2: 'N' floating-point numbers L_i representing the length of each rope[cite: 16].

Output:
- A floating-point number keeping exactly 2 decimal places representing the maximum possible length[cite: 16].

Constraints:
- 1 <= N <= 10000[cite: 16]
- 1 <= K <= 10000[cite: 16]
- 1 <= L_i <= 100000[cite: 16]
"""

n, k = map(int, input().split())
numbers = list(map(float, input().split()))
def check(logs, minPieces, currLength):
    if currLength == 0:
        return True
    total = 0
    for i in logs:
        total += int(i / currLength)
    return total >= minPieces
def rope(logs, minPieces):
    low = 0.0
    high = max(logs)
    ans = 0.0
    for _ in range(150):
        mid = (low + high) / 2
        if check(logs, minPieces, mid):
            ans = mid
            low = mid
        else:
            high = mid
    return ans
result = rope(numbers, k)
s = f"{result:.10f}"
parts = s.split('.')
truncated_str = parts[0] + '.' + parts[1][:2]
print(truncated_str)