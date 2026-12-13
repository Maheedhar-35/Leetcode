class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        let="abcdefghijklmnopqrstuvwxyz"
        s=list(s)
        for i in range(1,len(s),2):
            s[i]=let[(let.index(s[i-1])+int(s[i]))%26]
        return "".join(s)