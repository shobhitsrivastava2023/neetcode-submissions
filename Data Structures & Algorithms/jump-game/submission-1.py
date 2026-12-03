class Solution:
    def canJump(self, nums: List[int]) -> bool:

        pnt1 = 0
        maxReach = 0

        while pnt1 < len(nums) - 1:

            if pnt1 > maxReach:
                return False

            maxReach = max(maxReach, pnt1 + nums[pnt1])

            pnt1 += 1

        return maxReach >= len(nums) - 1
             
        