class Solution(object):
    def largestNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: str
        """
        arr=[str(x) for x in nums]
        arr.sort(cmp=lambda a, b: cmp(b + a, a + b))
        if arr[0] == "0":
            return "0"
        return "".join(arr)