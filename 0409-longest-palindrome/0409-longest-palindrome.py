class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: int
        """
        res=0
        s=list(s)
        st=list(set(s))
        count=0
        for i in st:
            val=s.count(i)
            if val>1:
                if val%2==0:
                    res+=val
                else:
                    res+=(val-1)
                    count+=1
            else:
                count+=1    
        return res if count==0 else res+1