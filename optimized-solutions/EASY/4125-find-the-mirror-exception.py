"""Optimized Alternative — NOT submitted/verified on LeetCode.

Original Accepted Submission: EASY/4125-find-the-mirror-exception.py
(O(n^2 * d) time, O(d) space)

Approach: Precompute a hash set of nums so each reversed integer check runs in O(1) average time.
Time Complexity: O(n * d) where d is max digit length
Space Complexity: O(n)
Why it is better: Replaces O(n) list membership checks with O(1) hash set lookups.
"""


class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        seen = set(nums)
        for num in nums:
            mirrored = int(str(num)[::-1])
            if mirrored not in seen:
                return num
        return -1
