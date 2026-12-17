class Solution:
    def maxDifference(self, nums: list[int]) -> int:
        n=len(nums)
        dp1=0
        dp2=0
        for i in range(n-1,-1,-1):
            val1=nums[i]
            best=val1-dp1 if val1%3==0 else val1 + dp1
            if i+1 < n:
                val2=nums[i]+nums[i+1]
                opt2=val2-dp2 if val2%3==0 else val2+dp2
                if opt2 > best:
                    best = opt2
            dp2=dp1
            dp1=best
        return dp1
        