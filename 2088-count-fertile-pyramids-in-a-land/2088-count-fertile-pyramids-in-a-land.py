class Solution:
    def cnt(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0]) if grid else 0

        ans = 0
        for i in range(1, m):
            for j in range(1, n - 1):
                if grid[i][j] == 1 and grid[i - 1][j] >= 1:
                    grid[i][j] = min(grid[i - 1][j - 1], grid[i - 1][j + 1]) + 1
                    ans += grid[i][j] - 1

        return ans

    def countPyramids(self, grid: list[list[int]]) -> int:
        grid_c = [r[:] for r in grid[::-1]]
        return self.cnt(grid) + self.cnt(grid_c)