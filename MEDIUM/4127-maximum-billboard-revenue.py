from bisect import bisect_right
class Solution:
    def maxRevenue(self, positions: list[int], revenue: list[int], gap: int, boost: int) -> int:
        
        n = len(positions) 
        dp0 = [0]*n
        dp1 = [0]*n
        dp_dig=[0]*n
        for i in range(n):
            pos=positions[i]
            rev=revenue[i]
            p1=bisect_right(positions,pos-gap)-1
            p2=bisect_right(positions,pos-2*gap)-1
            normal=rev+(dp0[p1]if p1>=0 else 0)
            skip=dp0[i-1]if i>0 else 0
            dp0[i]=max(skip,normal)
            normal1=rev+max(dp1[p1]if p1>=0 else 0,dp_dig[p2] if p2>=0 else 0)
            digital=(boost*rev)+(dp0[p2]if p2>=0 else 0)
            skip1=dp1[i-1] if i>0 else 0
            dp_dig[i]=max(dp_dig[i-1]if i>0 else 0,digital)
            dp1[i]=max(skip1,normal1)
        return max(dp0[-1],dp1[-1],dp_dig[-1])
            
            
        