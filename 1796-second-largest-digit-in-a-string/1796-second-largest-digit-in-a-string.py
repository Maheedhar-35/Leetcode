class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        arr=[int(x) for x in s if x in "1234567890"]
        arr=list(set(arr))
        if len(arr)<2:
            return -1
        arr.sort()
        return arr[-2]