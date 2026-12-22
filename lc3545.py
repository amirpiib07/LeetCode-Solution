
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        m = [0] * 26

        for ch in s:
            m[ord(ch) - ord('a')] += 1

        freq = sorted(x for x in m if x > 0)

        return sum(freq[:max(0, len(freq) - k)])
