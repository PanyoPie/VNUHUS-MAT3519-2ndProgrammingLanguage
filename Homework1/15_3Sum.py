class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        a = []
        l = len(nums)

        for i in range(l):
            if i != 0 and nums[i] == nums[i - 1]:
                continue
            
            j = i + 1
            k = l - 1

            while j < k:
                t = nums[i] + nums[j] + nums[k]

                if t > 0:
                    k -= 1
                elif t < 0:
                    j += 1
                else:
                    a.append([nums[i], nums[j], nums[k]])
                    j += 1

                    while nums[j] == nums[j - 1] and j < k:
                        j += 1
        
        return a