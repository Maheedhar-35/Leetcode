class Solution(object):
    def kthSmallestPrimeFraction(self, arr, k):
        """
        :type arr: List[int]
        :type k: int
        :rtype: List[int]
        """
        n=len(arr)
        fractions=[]

        for i in range(n):
            for j in range(i, n):
                fractions.append((float(arr[i]) / arr[j], arr[i], arr[j]))

        fractions.sort()
        return [fractions[k - 1][1], fractions[k - 1][2]]