class Solution(object):
    def missingNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        M=max(nums)
        arr=[x for x in range(M+1)]
        res=[x for x in arr if x not in nums]
        return res[0] if res!=[] else M+1