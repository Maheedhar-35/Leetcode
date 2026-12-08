class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n=len(nums)
        res=0
        tot=sum(nums)
        st=0
        diff=float("inf")
        for i in range(n):
            st+=nums[i]
            tot-=nums[i]
            if i==n-1:
                if diff>round(sum(nums)/(i+1)):
                    dif=round(sum(nums)/(i+1))
                    res=i
                continue
            if i!=n-1 and diff>abs(st//(i+1)-tot//(n-i-1)):
                diff=abs(round(st/(i+1))-round(tot//(n-i-1)))
                res=i
        return res