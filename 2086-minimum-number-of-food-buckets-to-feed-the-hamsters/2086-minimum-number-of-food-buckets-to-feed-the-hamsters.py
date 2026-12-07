class Solution(object):
    def minimumBuckets(self, hamsters):
        """
        :type hamsters: str
        :rtype: int
        """
        if 'HHH' in hamsters or hamsters[:2] in 'HH' or hamsters[-2:] in 'HH':
            return -1
        return hamsters.count('H') - hamsters.count('H.H')