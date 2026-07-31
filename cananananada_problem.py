'''
Canadian Computing Competition: 2017 Stage 1, Junior #4

Wendy has an LED clock radio, which is a 12-hour clock, displaying times from 12 : 00 to 11 : 59. The hours do not have leading zeros but minutes may have leading zeros, such as 2 : 07 or 11 : 03.

When looking at her LED clock radio, Wendy likes to spot arithmetic sequences in the digits. For example, the times 12 : 34 and 2 : 46 are some of her favourite times, since the digits form an arithmetic sequence.

A sequence of digits is an arithmetic sequence if each digit after the first digit is obtained by adding a constant common difference. For example, 1, 2, 3, 4 is an arithmetic sequence with a common difference of 1, and 2, 4, 6 is an arithmetic sequence with a common difference of 2.

Suppose that we start looking at the clock at noon (that is, when it reads 12 : 00) and watch the clock for some number of minutes. How many instances are there such that the time displayed on the clock has the property that the digits form an arithmetic sequence?

Input Specification

The input contains one integer D (0 <= D <= 1 000 000 000), which represents the duration that the clock is observed.
For 4 of the 15 available marks, D <= 10 000.

Output Specification

Output the number of times that the clock displays a time where the digits form an arithmetic sequence starting from noon (12 : 00) and ending after D minutes have passed, possibly including the ending time.

Sample Input 1
34

Sample Output 1
1

Explanation for Sample Output 1

Between 12 : 00 and 12 : 34, there is only the time 12 : 34 for which the digits form an arithmetic sequence.

Sample Input 2
180

Sample Output 2
11

Explanation for Sample Output 2

Between 12 : 00 and 3 : 00, the following times form arithmetic sequences in their digits (with the difference shown):
* 12 : 34 (difference 1),
* 1 : 11 (difference 0),
* 1 : 23 (difference 1),
* 1 : 35 (difference 2),
* 1 : 47 (difference 3),
* 1 : 59 (difference 4),
* 2 : 10 (difference -1),
* 2 : 22 (difference 0),
* 2 : 34 (difference 1),
* 2 : 46 (difference 2),
* 2 : 58 (difference 3).
'''

def check(h, m):
    s = str(h)
    if m < 10:
        s += '0'
    s += str(m)
    
    if len(s) == 3:
        return (ord(s[1]) - ord(s[0])) == (ord(s[2]) - ord(s[1]))
    else:
        return (ord(s[1]) - ord(s[0])) == (ord(s[2]) - ord(s[1])) == (ord(s[3]) - ord(s[2]))

def main():
    d = int(input().strip())
    cnt = 0
    h, m = 12, 0
    for _ in range(720):
        if check(h, m):
            cnt += 1
        m += 1
        if m == 60:
            m = 0
            h += 1
            if h == 13:
                h = 1       
    ans = (d // 720) * cnt
    h, m = 12, 0
    for _ in range((d % 720) + 1):
        if check(h, m):
            ans += 1
        m += 1
        if m == 60:
            m = 0
            h += 1
            if h == 13:
                h = 1
                
    print(ans)
main()