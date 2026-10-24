"""
Problem: 12. Sum of Two Values [Problem ID: 14095]

Description:
Given an array of n integers, find two values at distinct positions whose sum 
equals a target sum x.

Input:
- Line 1: Two integers 'n' (array size) and 'x' (target sum).
- Line 2: 'n' space-separated integers a_1, a_2, ..., a_n representing the array values.

Output:
- Print two integers representing the 1-based positions of the two values.
- If multiple solutions exist, any valid pair of positions may be printed.
- If no solution exists, print `IMPOSSIBLE`.

Constraints:
- 1 <= n <= 2 * 10^5
- 1 <= x, a_i <= 10^9
"""

n, x = map(int, input().split())
array1 = list(map(int, input().split()))
array = sorted((val, idx + 1) for idx, val in enumerate(array1))
answer = []
left = 0
right = n - 1
while left < right:
    current_sum = array[left][0] + array[right][0]
    if current_sum == x:
        pos1 = min(array[left][1], array[right][1])
        pos2 = max(array[left][1], array[right][1])
        answer.append((pos1, pos2))
        break 
    elif current_sum < x:
        left += 1
    else:
        right -= 1
if answer:
    for pair in answer:
        print(pair[0], pair[1])
else:
    print("IMPOSSIBLE")