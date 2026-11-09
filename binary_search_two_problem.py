"""
Problem: 16. Binary search 2 [Problem ID: 9331][cite: 18]

Description:
Given an ordered list of n numbers in ascending order, use binary search to find the 
1-based position of the first number that is strictly greater than each given search value m_i[cite: 18].

Input:
- Line 1: An integer 'n' representing the size of the array[cite: 18].
- Line 2: 'n' integers a_i representing the ordered sequence[cite: 18].
- Line 3: Several integers m_i representing the numbers to be searched (up to S numbers)[cite: 18].

Output:
- Output the 1-based positions of the first numbers greater than each m_i, separated by spaces[cite: 18].

Constraints:
- 0 < n <= 10^5[cite: 18]
- 0 <= a_i <= 10^6[cite: 18]
- 0 <= m_i <= 10^6[cite: 18]
- 0 < S <= 1000[cite: 18]
"""

from bisect import bisect_right
n = int(input())
sequence = list(map(int, input().split()))
numbers = map(int, input().split())
def binarySearch(array, target):    
    idx = bisect_right(array, target)
    return idx + 1           
results = [binarySearch(sequence, number) for number in numbers]
print(*results)