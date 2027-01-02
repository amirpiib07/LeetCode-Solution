class Solution:
    def secondHighest(self, s: str) -> int:
        ans, out = -1, -1
        for x in s:
            if 97 <= ord(x) <= 122:
                continue
            digit = ord(x) - ord('0')
            if ans < digit:
                out = ans
                ans = digit 
            elif out < digit and digit != ans:
                out = digit
                
        return out if out != ans else -1