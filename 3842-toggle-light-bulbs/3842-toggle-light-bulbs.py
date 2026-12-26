class Solution(object):
    def toggleLightBulbs(self, bulb):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        dct={}
        for i in range(len(bulb)):
            if bulb[i] in dct:
                dct[bulb[i]]=not dct[bulb[i]]
            else:
                dct[bulb[i]]=True
        arr=[k for k, v in dct.items() if v is True]
        return sorted(arr)