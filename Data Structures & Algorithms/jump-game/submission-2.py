class Solution:
    def canJump(self, nums: List[int]) -> bool:

        pnt1 = 0 
        maxreach = 0 

        while pnt1 < len(nums) - 1: 
            if pnt1 > maxreach: 
                return False 
            
            maxreach = max(maxreach, pnt1 + nums[pnt1])
            pnt1 += 1 
        
        return maxreach >= len(nums) -  1
        