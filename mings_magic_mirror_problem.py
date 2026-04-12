"""
Problem: 13. Ming's Magic Mirror [ID: 9315]

Description:
    Xiao Ming has a magical mirror that doubles objects. When a necklace 
    is brought near the mirror, the reflected image becomes real and 
    attaches to the original in a reversed (mirrored) fashion. 
    For example, a necklace 'CD' becomes 'CDDC'. If 'CDDC' is mirrored, 
    it becomes 'CDDCCDDC'. Given a final necklace string, determine 
     the minimum possible length of the initial necklace.

Input:
    A string consisting of uppercase letters (length n <= 100,000) 
    representing the final finished necklace.

Output:
    A single integer representing the minimum possible length of the 
    initial necklace before any mirroring occurred.

Example:
    Input: CDDCCDDC
    Output: 2
    
    Explanation: 
    'CDDCCDDC' is a mirrored version of 'CDDC', which in turn is a 
    mirrored version of 'CD'. 'CD' cannot be further reduced as it 
    is not a palindrome formed by mirroring. Minimum length is 2.

Technical Constraints:
    - Time Limit: 1000ms
    - Memory Limit: 256000kB
"""

s = input()
n = len(s)
while n % 2 == 0:
  first = s[:n//2]
  second = s[n//2:n]
  if first == second[::-1]:
    n = n // 2
  else:
    break
print(n)