class Solution:
    def minOperations(self, nums: list[int]) -> int:
        p={}
        def find(x):
            while p.setdefault(x,x)!=x:
                p[x]=p[p[x]]
                x=p[x]
            return x
        ans=0
        for i in range(len(nums)//2):
            a,b=find(nums[i]),find(nums[-1-i])
            if a!=b:
                p[a]=b
                ans+=1
        return ans













