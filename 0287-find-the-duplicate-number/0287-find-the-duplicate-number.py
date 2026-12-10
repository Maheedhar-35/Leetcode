class Solution(object):
    def findDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        vals=list(set(nums))
        return (sum(nums)-sum(vals))//(len(nums)-len(vals))