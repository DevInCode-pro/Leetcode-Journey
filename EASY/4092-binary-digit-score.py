class Solution:
    def calculateScore(self, a: int, b: int) -> int:
        result=0
        binA= (bin(a)[2:])
        binB=(bin(b)[2:])
        s1=binA.count('1')
        s2=binB.count('1')
        if (s1>=s2):
            result = s1*s2
        else:
            result = s2//s1
        return result
        