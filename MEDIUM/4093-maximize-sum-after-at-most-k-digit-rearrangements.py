class Solution:
    def maximizeSum(self, nums: list[int], k: int) -> int:
        og_nums=sum(nums)
        gains=[]
        for max_val in nums:
            chars=list(str(max_val))
            sorted_nums=int("".join(sorted(chars,reverse=True)))
            a=sorted_nums-max_val
            if (a>0):
                gains.append(a)
        gains.sort(reverse=True)
        for i in range(min(k,len(gains))):
            og_nums=og_nums+gains[i]
        return og_nums
                
                
        
        
        
        
        
        