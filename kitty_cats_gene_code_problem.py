"""
Module for solving the 'Kitty Cat's Gene Code' bitstring compression problem.

Problem Summary:
----------------
Rewrite a binary bitstring into a compressed ABC string based on recursive 
coding rules.

Logic:
------
* **ABC Coding Rules**:
    - If string S contains only '0': Output "A".
    - If string S contains only '1': Output "B".
    - Otherwise: Output "C" + T(s1) + T(s2), where s1 and s2 are the 
      first and second halves of the string.
* **Input Property**: The bitstring length is always a positive power 
  of 2.

Recursive Transformation Example:
---------------------------------
T(01001011) -> C + T(0100) + T(1011)
            -> C + [C + T(01) + T(00)] + [C + T(10) + T(11)]
            -> ... results in "CCCABCCBAB".

Constraints:
------------
* Bitstring length: Len <= 256.
* Time Limit: 1000ms; Memory Limit: 128MB.
"""

s = input()
def decode(s):
    if '0' not in s:
        return 'B'
    if '1' not in s:
        return 'A'
    half = len(s)//2
    return f"C{decode(s[:half])}{decode(s[half:])}"
print(decode(s))