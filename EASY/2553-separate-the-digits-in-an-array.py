class Solution:
    def separateDigits(self, nums: list[int]) -> list[int]:
        result = []
        for num in nums:
            s = str(num)
            for ch in s:
                result.append(int(ch))
        return result
        