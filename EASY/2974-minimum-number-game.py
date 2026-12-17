from functools import reduce
from operator import concat
from typing import List


class Solution:
    def numberGame(self, nums: List[int]) -> List[int]:
        it = iter(sorted(nums))
        return reduce(concat, [(b, a) for a, b in zip(it, it)])
