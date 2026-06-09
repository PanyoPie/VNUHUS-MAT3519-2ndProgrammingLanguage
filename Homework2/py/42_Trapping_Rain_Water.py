class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        l = 0
        r = n - 1

        lMax = 0
        rMax = 0
        t = 0

        while l < r:
          lMax = max(lMax, height[l])
          rMax = max(rMax, height[r])

          if lMax < rMax:
            t += lMax - height[l]
            l += 1
          else:
            t += rMax - height[r]
            r -= 1
          
        return t