from functools import reduce


class Solution:
    def deckRevealedIncreasing(self, d: list[int]) -> list[int]:
        return reduce(lambda q,v:[v]+q[-1:]+q[:-1],sorted(d)[::-1],[])
