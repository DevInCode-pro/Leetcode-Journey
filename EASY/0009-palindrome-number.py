class Solution:
    def isPalindrome(self, x: int) -> bool:
        num=x
        remainder=0
        while num>0:
            rem=num%10
            remainder=(remainder*10)+rem
            num=num//10
        if remainder==x:
            return True
        else:
            return False
        