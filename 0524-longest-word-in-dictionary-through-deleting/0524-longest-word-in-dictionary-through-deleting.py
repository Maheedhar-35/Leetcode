class Solution(object):
    def findLongestWord(self, s, dictionary):
        """
        :type s: str
        :type dictionary: List[str]
        :rtype: str
        """
        res = ""
        
        for word in dictionary:
            it = iter(s)
            if all(char in it for char in word):
                if len(word) > len(res) or (len(word) == len(res) and word < res):
                    res = word
                    
        return res