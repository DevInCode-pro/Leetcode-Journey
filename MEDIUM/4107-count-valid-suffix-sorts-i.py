class Solution:
    def countSuffix(self, nums: list[int], target: list[int]) -> int:
        n = len(nums)
        mismatched = 0
        for i in range(n):
            if nums[i]!= target[i]:
                mismatched += 1
        frequent= [0]*100001
        diffs = 0
        countofvalid = 0
        for i in range(n-1,-1,-1):
            if i < n-1 and target[i] < target [i+1]:
                break
            if nums[i]!= target[i]:
                mismatched -=1
            if frequent[nums[i]]==0:
                diffs+=1
            frequent[nums[i]]+=1
        
            if frequent[nums[i]]==0:
                diffs-=1
            if frequent[target[i]]==0:
                diffs+=1
            frequent[target[i]]-=1
            if frequent[target[i]]==0:
                diffs-=1
            if mismatched==0 and diffs==0:
                countofvalid+=1
        return countofvalid
            
            
        
        
        