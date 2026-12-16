class Solution(object):
    def increasingTriplet(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        first = float('inf')
        sec = float('inf')
        
        for n in nums:
            if n <= first:
                first = n         
            elif n <= sec:
                sec = n       
            else:
                return True       
                
        return False
