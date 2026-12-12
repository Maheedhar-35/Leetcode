class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        vals=[abs(x) for x in nums]
        res=max(vals)
        vals.pop(vals.index(max(vals)))
        res=res*max(vals)
        return res*(10**5)