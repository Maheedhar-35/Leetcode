class Solution(object):
    def largestSumAfterKNegations(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        for i in range(k):
            idx=nums.index(min(nums))
            nums[idx]=(-1)*nums[idx]
        return sum(nums)