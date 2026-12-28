class Solution(object):
    def findUnsortedSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        arr=sorted(nums)
        first=len(nums)-1
        last=0
        if arr==nums:
            return 0
        for i in range(len(nums)):
            if arr[i]!=nums[i]:
                first=min(first,i)
                last=max(last,i)
        return last-first+1