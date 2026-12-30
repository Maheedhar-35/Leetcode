class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        res=""
        val=0
        for i in arr:
            if arr.count(i)==1:
                val+=1
            if val==k:
                res=i
                break
        return res