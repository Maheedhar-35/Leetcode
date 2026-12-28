class Solution(object):
    def sortArrayByParity(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        res1=[]
        res2=[]
        for i in nums:
            if i%2==0:
                res1.append(i)
            else:
                res2.append(i)
        return res1+res2