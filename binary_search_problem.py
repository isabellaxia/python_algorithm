"""
Problem: 12. Binary Search [Problem ID: 1037][cite: 16]

Description:
Given an array of n numbers sorted in ascending order, use binary search to determine 
whether each given query number m_i exists[cite: 16]. If it exists, output its 1-based first 
occurrence position from left to right; otherwise, output 0[cite: 16].

Input:
- Line 1: An integer 'n' representing the size of the array[cite: 16].
- Line 2: 'n' integers a_i representing the sorted sequence[cite: 16].
- Line 3: Several integers m_i (up to S) representing the numbers to be searched[cite: 16].

Output:
- For each query m_i, output the 1-based position of its first occurrence, separated by spaces; 
  output 0 if the number does not exist[cite: 16].

Constraints:
- 0 < n <= 10^5[cite: 16]
- 0 <= a_i <= 10^6[cite: 16]
- 0 <= m_i <= 10^6[cite: 16]
- m_i has a maximum of 10^6 queries/elements[cite: 16]
"""

from bisect import bisect_left
n = int(input())
sequence = list(map(int, input().split()))
numbers = map(int, input().split())
def binarySearch(array, target):    
    idx = bisect_left(array, target)
    if idx < len(array) and array[idx] == target:
        return idx + 1  
    return 0           
results = [binarySearch(sequence, number) for number in numbers]
print(*results)