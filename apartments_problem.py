"""
Problem: 14. Apartments [Problem ID: 14016][cite: 16]

Description:
There are n applicants and m free apartments, and your task is to distribute the apartments 
so that as many applicants as possible get one[cite: 16]. Each applicant has a desired apartment size 
and will accept any apartment whose size is within k of their desired size (between x-k and x+k)[cite: 16].

Input:
- Line 1: Three integers 'n' (number of applicants), 'm' (number of apartments), and 'k' (maximum allowed size difference)[cite: 16].
- Line 2: 'n' integers a_1, a_2, ..., a_n representing the desired apartment size of each applicant[cite: 16].
- Line 3: 'm' integers b_1, b_2, ..., b_m representing the size of each apartment[cite: 16].

Output:
- A single integer representing the maximum number of applicants who will get an apartment[cite: 16].

Constraints:
- 1 <= n, m <= 2 * 10^5[cite: 16]
- 0 <= k <= 10^9[cite: 16]
- 1 <= a_i, b_i <= 10^9[cite: 16]
"""

n, m, k = map(int, input().split())
desired = list(map(int, input().split()))
size = list(map(int, input().split()))
desired.sort()
size.sort()
match = 0
j = 0
for number in desired:
    while j < len(size) and size[j] < number - k:
        j += 1
    if j < len(size) and size[j] <= number + k:
        match += 1
        j += 1  
print(match)