class Solution(object):
    def wordPattern(self, pattern, s):
        """
        :type pattern: str
        :type s: str
        :rtype: bool
        """
        res={}
        s=s.split(" ")
        i=-1
        if len(pattern)!=len(s):
            return False
        for char in pattern:
            i+=1
            if char in res:
                if res[char]==s[i] :
                    continue
                else:
                    return False
            elif char not in res and s[i] in res.values():
                return False
            else:
                res[char]=s[i]
        return True