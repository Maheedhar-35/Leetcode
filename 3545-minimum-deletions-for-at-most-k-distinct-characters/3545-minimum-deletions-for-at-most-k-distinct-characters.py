class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        s=list(s)
        st=list(set(s))
        if len(st)<k:
            return 0
        count=[s.count(x) for x in st]
        count.sort()
        return sum(count[0:len(st)-k])