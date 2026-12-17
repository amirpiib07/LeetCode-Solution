class Solution:
    def longestArithmetic(self, a: List[int]) -> int:
        n = len(a)
        if n <= 3:
            return n
        pref, suff = [2] * n, [2] * n
        pref[0], suff[n - 1] = 1, 1

        for j in range(2, n):
            if a[j] - a[j - 1] == a[j - 1] - a[j - 2]:
                pref[j] = pref[j - 1] + 1

        for j in range(n - 3, -1, -1):
            if a[j + 1] - a[j] == a[j + 2] - a[j + 1]:
                suff[j] = suff[j + 1] + 1

        out = max(1 + suff[1], suff[0], 1 + pref[n - 2])

        for j in range(1, n - 1):
            out = max(out, 1 + pref[j - 1], 1 + suff[j + 1])
            if (a[j + 1] - a[j - 1]) % 2 == 0:
                d = (a[j + 1] - a[j - 1]) // 2
                left = pref[j - 1] if (j >= 2 and a[j - 1] - a[j - 2] == d) else 1
                right = suff[j + 1] if (j + 2 < n and a[j + 2] - a[j + 1] == d) else 1
                out = max(out, left + 1 + right)

        return out
