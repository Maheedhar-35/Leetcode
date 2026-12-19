class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        val=0
        for i in words:
            if s[val:val+len(i)]!=i:
                return False
            val+=len(i)
            if val==len(s):
                return True
        return False