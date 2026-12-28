class Solution(object):
    def findPairs(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        def find(num, arr, start):
            low = start
            high = len(arr) - 1
            while low <= high:
                mid = (low + high) // 2
                if arr[mid] > num:
                    high = mid - 1
                elif arr[mid] < num:
                    low = mid + 1
                else:
                    return True
            return False

        nums.sort()
        res=0
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            if find(nums[i] + k, nums, i + 1):
                res += 1
        return res
