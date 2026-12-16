from typing import List

class Solution:
    def longestSubarray(self, a: List[int]) -> int:
        n = len(a)
        if n <= 2:
            return n
            
        pref, suff = [1] * n, [1] * n
        
        for j in range(1, n):
            if a[j] >= a[j - 1]:
                pref[j] += pref[j - 1]
                
        for j in range(n - 2, -1, -1):
            if a[j] <= a[j + 1]:
                suff[j] += suff[j + 1]
                
        
        out = max(1 + suff[1], 1 + pref[n - 2])
        
        for j in range(1, n - 1):
            if a[j - 1] <= a[j + 1]:
                out = max(out, pref[j - 1] + 1 + suff[j + 1])
            else:
                out = max(out, pref[j - 1] + 1, suff[j + 1] + 1)
                
        return out
