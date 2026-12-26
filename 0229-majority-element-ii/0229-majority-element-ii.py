class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        dct={}
        for i in nums:
            if i in dct:
                dct[i]+=1
            else:
                dct[i]=1
        arr=[k for k, v in dct.items() if v > len(nums)/3]
        return arr