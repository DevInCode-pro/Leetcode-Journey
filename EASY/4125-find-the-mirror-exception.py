class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        for num in nums:
            mir_num=int(str(num)[::-1])
            if mir_num not in nums:
                return num
        return -1
        