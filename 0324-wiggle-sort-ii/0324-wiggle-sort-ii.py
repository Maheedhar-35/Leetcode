class Solution(object):
    def wiggleSort(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        arr = sorted(nums)
        j = 0
        mid = (len(nums) - 1) // 2
        
        for i in range(len(nums)):
            if i % 2 == 0:
                nums[i] = arr[mid - j]
                j += 1
            else:
                nums[i] = arr[len(nums) - j]

        