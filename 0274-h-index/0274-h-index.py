class Solution(object):
    def hIndex(self, citations):
        """
        :type citations: List[int]
        :rtype: int
        """
        bol=True
        h=1
        while bol:
            count=0
            for i in citations:
                if i >=h:
                    count+=1
            if count<h:
                return h-1
            if h==len(citations):
                return h
            h+=1
