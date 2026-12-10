class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """ 
        arr = {val: i for i, val in enumerate(nums)}

        for old_val, new_val in operations:
            idx = arr[old_val]
            nums[idx] = new_val
            arr[new_val] = idx

        return nums