class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        totalsum = nums[0]
        cursum = 0 

        for num in nums: 
            if cursum < 0: 
                cursum = 0 
            cursum += num 

            totalsum = max(totalsum, cursum)
    
        return totalsum
        