class Solution(object):
    def canAliceWin(self, n):
        """
        :type n: int
        :rtype: bool
        """
        val=False
        norm=True
        base=10
        while n>0:
            if norm==True :
                if n-base>=0:
                    val=True
            else:
                if n-base>=0:
                    val=False
            norm=not norm
            n-=base
            base-=1
        return val