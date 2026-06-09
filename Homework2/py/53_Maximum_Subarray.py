class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        minP = 0
        t = 0
        r = nums[0]

        for i in nums:
          t += i

          r = max(r, t - minP)
          minP = min(minP, t)
        
        return r