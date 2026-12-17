"""Optimized Alternative — NOT submitted/verified on LeetCode.

Original Accepted Submission: EASY/1385-find-the-distance-value-between-two-arrays.py
(O(n * m) time, O(1) space)

Approach: Sort a copy of arr2 and binary-search whether any value falls in [a - d, a + d].
Time Complexity: O((n + m) log m)
Space Complexity: O(m)
Why it is better: Scales logarithmically per query element instead of scanning all of arr2.
"""

from bisect import bisect_left


class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        sorted_arr2 = sorted(arr2)
        m = len(sorted_arr2)
        count = 0
        for a in arr1:
            idx = bisect_left(sorted_arr2, a - d)
            if idx == m or sorted_arr2[idx] > a + d:
                count += 1
        return count
