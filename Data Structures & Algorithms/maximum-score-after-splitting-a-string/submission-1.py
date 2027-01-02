class Solution:
    def maxScore(self, s: str) -> int:
        zeroes = 0
        ones = s.count('1')
        p = 0

        for i in range(len(s)-1):
            if s[i] == '0':
                zeroes += 1
            else:
                ones -= 1
            p = max(p, zeroes + ones)
        return p