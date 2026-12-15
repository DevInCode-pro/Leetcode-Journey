class Solution(object):
    def permuteUnique(self, nums):
        return reduce(lambda a,n:[l[:i]+[n]+l[i:]for l in a for i in xrange((l+[n]).index(n)+1)],nums,[[]])

        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        