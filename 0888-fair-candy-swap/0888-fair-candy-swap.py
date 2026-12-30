class Solution(object):
    def fairCandySwap(self, aliceSizes, bobSizes):
        """
        :type aliceSizes: List[int]
        :type bobSizes: List[int]
        :rtype: List[int]
        """
        sa=sum(aliceSizes)
        sb=sum(bobSizes)
        diff=(sb-sa)//2
        for i in aliceSizes:
            if i+diff in bobSizes:
                return [i,i+diff]