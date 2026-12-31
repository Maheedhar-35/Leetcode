class Solution(object):
    def customSortString(self, order, s):
        """
        :type order: str
        :type s: str
        :rtype: str
        """
        res=""
        rem=""
        for i in s:
            if i not in order:
                rem+=i
        for i in order:
            res+=i*s.count(i)
        return res+rem
