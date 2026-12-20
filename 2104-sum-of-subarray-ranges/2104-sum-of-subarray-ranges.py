class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        res=0
        for i in range(len(nums)):
            m=nums[i]
            M=nums[i]
            for j in range(i+1,len(nums)):
                M=max(M,nums[j])
                m=min(m,nums[j])
                res+=(M-m)
        return res
