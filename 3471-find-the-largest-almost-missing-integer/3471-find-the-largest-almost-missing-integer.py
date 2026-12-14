class Solution(object):
    def largestInteger(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        res = {num: 0 for num in set(nums)}
        
        for i in range(len(nums) - k + 1):
            for j in set(nums[i:i+k]):
                res[j] += 1
                
        valid = [num for num, count in res.items() if count == 1]
        return max(valid) if valid else -1
