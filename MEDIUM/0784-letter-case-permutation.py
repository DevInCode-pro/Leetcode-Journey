class Solution:
    def letterCasePermutation(self, s: str) -> list[str]:
        ans = []
        n = len(s)
        
        def helper(i, curr):
            if i == n:
                ans.append(''.join(curr))
                return
            helper(i+1, curr + [s[i]])
            if s[i].isalpha():
                helper(i+1, curr + [s[i].swapcase()])
                
        helper(0, [])
        return ans
        