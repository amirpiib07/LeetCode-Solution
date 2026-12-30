class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d, cnt = {}, 0

        for x in arr:
            d[x] = d.get(x, 0) + 1

        for x in arr:
            if d[x] == 1:
                cnt += 1
            if cnt == k:
                return x

        return ""
