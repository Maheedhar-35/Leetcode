class Solution(object):
    def triangleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()
        count=0
        n=len(nums)
        for k in range(n - 1, 1, -1):
            start=0
            end=k-1
            while start<end:
                if nums[start]+nums[end]>nums[k]:
                    count+=end - start
                    end-=1
                else:
                    start+=1
        return count