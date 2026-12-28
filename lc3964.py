class Solution:
    def minLights(self, lights: list[int]) -> int:
      n = len(lights)
      pref = [0] * (n + 1)
      for j in range(n):
          if lights[j] > 0:
              l = max(0, j - lights[j])
              r = min(n - 1, j + lights[j])
              pref[l] += 1
              if r + 1 < n:
                  pref[r + 1] -= 1
      i, cumSum, idx = [False] * n, 0, 0
      for x in pref:
          cumSum += x
          if idx < n: i[idx] = cumSum > 0
          idx += 1
      j, out = 0, 0
      while j < n:
          if i[j]:
              j += 1
              continue
          out += 1
          j += 3
      return out