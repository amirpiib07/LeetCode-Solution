class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m = len(land)
        n = len(land[0]) if land else 0
        ans = []
        for j in range(m):
            for k in range(n):
                if land[j][k] == 0:
                    continue
                r, c = j, k
                while r < m and land[r][k] == 1:
                    r += 1
                while c < n and land[j][c] == 1:
                    c += 1
                r = 0 if r == 0 else r - 1
                c = 0 if c == 0 else c - 1
                for l in range(j, r + 1):
                    for o in range(k, c + 1):
                        land[l][o] = 0
                ans.append([j, k, r, c])
        return ans