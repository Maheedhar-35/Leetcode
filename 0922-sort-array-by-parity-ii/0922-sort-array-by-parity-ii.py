class Solution(object):
    def sortArrayByParityII(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        even=[x for x in nums if x%2==0]
        odd=[x for x in nums if x%2!=0]
        res=[]

        for i in range(len(nums)):
            if i%2==0:
                res.append(even.pop(0))
            else:
                res.append(odd.pop(0))
        return res