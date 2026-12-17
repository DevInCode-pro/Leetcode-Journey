from functools import reduce


class Solution:
    def permuteUnique(self, nums):
        return reduce(
            lambda a, n: [l[:i] + [n] + l[i:] for l in a for i in range((l + [n]).index(n) + 1)],
            nums,
            [[]],
        )
