class Solution(object):
    def heightChecker(self, heights):
        """
        :type heights: List[int]
        :rtype: int
        """
        arr=sorted(heights)
        return sum(1 for i in range(len(arr)) if heights[i]!=arr[i])