class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        for _ in range(k):
            nums=[
                nums[i]+(i>0 and nums[i]> nums[i-1])-(i<n-1 and nums[i]<=nums[i+1])
                for i in range(n)
            ]
        return nums






