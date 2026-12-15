class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        MOD=10**9+7
        first=pow(26,k,MOD)
        remaining=pow(25,n-k,MOD)
        return (first*remaining)%MOD
        
        