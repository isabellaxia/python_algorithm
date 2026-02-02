'''
XCamp Homework Problem: https://learn.x-camp.org/ac/contest/74700C59E0007C80793AE2/problem/7618
Description:
In the information age, efficient data transmission is crucial. This problem requires you to write a decompression program for strings that have been compressed using a repetitive format.
Compression is represented by the format [count[string]], where count is the number of times the string inside the brackets should be repeated.
Single Compression: [6XJ] results in XJXJXJXJXJXJ.
Double Compression: [2[3XJ]] also results in XJXJXJXJXJXJ.
Triple Compression: [2[2[2AB]]] decompress to ABABABABABABABAB.
Format & Constraints
Input: A validly compressed single string.
Output: A single string consisting only of uppercase letters.
Length: String length does not exceed 20,000 characters.
Nesting: At most ten layers of compression (nested brackets).
Digits: Each compression factor is a single digit (less than 10).
Characters: Contains only uppercase letters, digits, [ and ].
Sample Walkthrough
Sample Input: QWQ[2TAT] Sample Output: QWQTATTAT
In this example, the part inside the brackets TAT is repeated 2 times, and then appended to the prefix QWQ.
'''

x = input()
def findClosingBracket(y, pos):
  count = 1
  index = pos + 1
  while index < len(y):
    if y[index] == '[':
      count += 1
    elif y[index] == ']':
      count -= 1
      if count == 0:
        return index
    index += 1
        
def decompression(x):
  if x == '':
    return x
  elif x[0] == '[':
    if len(x) >=2 and x[2] == '[':
        index2 = findClosingBracket(x, 0)
        return int(x[1]) * decompression(x[2:index2]) + decompression(x[index2+1:])
    else:
        index = x.find("]")
        s = x[0:index]
        number = int(s[1])
        return number * s[2:] + decompression(x[index + 1 :])
  else:
    index1 = x.find('[')
    if index1 == -1:
        return x
    s1 = x[0:index1]
    return s1 + decompression(x[index1:])
print(decompression(x))