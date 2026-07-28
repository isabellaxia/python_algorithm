"""
================================================================================
PROBLEM: K-th Permutation
================================================================================
Overview:
  Given two integers N and K, output the K-th permutation (1-indexed) of the 
  numbers from 1 to N in lexicographical order.

Mathematical Insight:
  - Factorial Number System: For a set of N numbers, fixing the first digit leaves 
    (N - 1)! remaining permutations.
  - The index of the element to select for the current position is given by 
    `(K - 1) // (N - 1)!`.
  - Updating K to `(K - 1) % (N - 1)! + 1` narrows down the search for the next 
    digit.

Algorithm Strategy:
  1. Factorial Pre-computation: Pre-calculate factorials from 0! to (N - 1)! 
     (or compute on the fly).
  2. Number Tracking: Maintain a list of available numbers `[1, 2, ..., N]`.
  3. Iterative Digit Selection:
     - Decrement K by 1 to convert to 0-based index (or handle 1-based offset).
     - For each position i from 0 to N - 1:
       a. Block size = (N - 1 - i)!
       b. Index = K // block_size
       c. Append `available[Index]` to the permutation sequence.
       d. Remove `available[Index]` from the available list.
       e. Update K = K % block_size.
  4. Output: Print the resulting sequence space-separated.

Complexity:
  - Time:  O(N^2) or O(N log N) — O(N) steps, each taking O(N) time for list 
           deletion (or O(log N) using a Fenwick tree / Segment tree).
  - Space: O(N) — Storage for the sequence of available numbers and the answer.
================================================================================
"""

n, k = map(int, input().split())
def dfs(n, k):
    numbers = list(range(1, n + 1))
    factorials = [1] * (n + 1)
    for i in range(1, n + 1):
        factorials[i] = factorials[i - 1] * i
    k -= 1
    output = []
    for i in range(n, 0, -1):
        permutations = factorials[i - 1]
        index = k // permutations
        output.append(numbers.pop(index))
        k %= permutations
    return ' '.join(map(str, output))
print(dfs(n, k))