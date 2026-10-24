"""
Problem: 13. Sum of Three Values [Problem ID: 14096][cite: 16]

Description:
Given an array of n integers, find three values at distinct positions (1-based indexing) 
whose sum equals a target sum x[cite: 16].

Input:
- Line 1: Two integers 'n' (array size) and 'x' (target sum)[cite: 16].
- Line 2: 'n' space-separated integers a_1, a_2, ..., a_n representing the array values[cite: 16].

Output:
- Print three space-separated integers representing the 1-based positions of the three values[cite: 16].
- If multiple solutions exist, any valid triplet of positions may be printed[cite: 16].
- If no solution exists, print `IMPOSSIBLE`[cite: 16].

Constraints:
- 1 <= n <= 5000[cite: 16]
- 1 <= x, a_i <= 10^9[cite: 16]
"""

import sys
def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    x = int(input_data[1])
    array1 = [int(val) for val in input_data[2:]]
    array = sorted((val, idx + 1) for idx, val in enumerate(array1))
    for i in range(n - 2):
        left = i + 1
        right = n - 1
        while left < right:
            current_sum = array[left][0] + array[right][0] + array[i][0]
            if current_sum == x:
                positions = sorted([array[i][1], array[left][1], array[right][1]])
                print(f"{positions[0]} {positions[1]} {positions[2]}")
                return
            elif current_sum < x:
                left += 1
            else:
                right -= 1
    print("IMPOSSIBLE")
solve()