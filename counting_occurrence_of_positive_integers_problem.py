"""
Problem: 4. Counting Occurrence of the Positive Integers
---------------------------------------------------------
Goal:
    Count the frequency of each unique positive integer in a given sequence 
    of length n (n <= 10^7) with values up to 10^15, and output each unique 
    value along with its frequency in ascending order of the values.

Constraints & Insights:
    - n <= 10^7, but the number of unique values is at most 50,000.
    - Values are up to 10^15, so direct array indexing (counting sort) cannot be used.
    - A hash map / hash table (e.g., `collections.Counter` or `dict` in Python, or 
      `std::unordered_map` / `std::map` in C++) allows O(1) average lookup/insertion.
    - Sorting the unique keys (<= 50,000) takes negligible time (O(K log K) where K <= 50,000).

Approach:
    1. Fast I/O: Read input numbers in stream/chunks due to large n (10^7).
    2. Maintain a frequency map (e.g., `dict` / `Counter`).
    3. Iterate through input integers and increment their count in the map.
    4. Extract all unique keys, sort them in ascending order, and print each 
       key along with its corresponding frequency.

Complexity:
    - Time Complexity: O(n + K log K), where n <= 10^7 and K <= 50,000 is the number 
      of unique values. Reading/counting takes O(n) time, and sorting keys takes O(K log K).
    - Space Complexity: O(K) — storing frequencies for at most 50,000 unique keys.
"""

n = int(input())
numbers = []
for _ in range(n):
  number = int(input())
  numbers.append(number)
counts = {}
for num in numbers:
  if num in counts:
    counts[num] += 1
  else:
    counts[num] = 1 
for num in sorted(counts):
  print(num, counts[num])