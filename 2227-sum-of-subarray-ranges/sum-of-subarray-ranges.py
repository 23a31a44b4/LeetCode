class Solution(object):
    def subArrayRanges(self, nums):
        n=len(nums)
        ans = 0
        for i in range(n):
            maxval = nums[i]
            minval = nums[i]
            for j in range(i+1,n):
                maxval = max(maxval,nums[j])
                minval = min(minval,nums[j])
                ans+= maxval - minval
        return ans
        
        