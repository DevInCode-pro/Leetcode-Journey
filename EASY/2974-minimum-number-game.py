from functools import reduce
from operator import concat


class Solution:
    def numberGame(self, nums: list[int]) -> list[int]:
        it = iter(sorted(nums))
        return reduce(concat, [(b, a) for a, b in zip(it, it)])
