class Solution:
    def rangeWeightedSum(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n=len(nums)
        bit1=[0]*(n+1)
        bit2=[0]*(n+1)
        def add(bit,i,delta):
            i+=1
            while i<=n:
                bit[i]+=delta
                i+=i&-i
        def query(bit,i):
            i+=1
            s=0
            while i>0:
                s+=bit[i]
                i-=i&-i
            return s
        for i,v in enumerate(nums):
            add(bit1,i,v)
            add(bit2,i,(i+1)*v)
        ans=[]
        for q in queries:
            if q[0]==1:
                _,idx,val=q
                diff=val-nums[idx]
                nums[idx]=val
                add(bit1,idx,diff)
                add(bit2,idx,(idx+1)*diff)
            else:
                _,l,r=q
                sum_v=query(bit1,r)-query(bit1,l-1)
                sum_iv=query(bit2,r)-query(bit2,l-1)
                ans.append(sum_iv-l*sum_v)
        return ans
            
        