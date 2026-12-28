class Solution(object):
    def findMinDifference(self, timePoints):
        """
        :type timePoints: List[str]
        :rtype: int
        """
        mnt=[]
        for i in timePoints:
            arr=i.split(":")
            mnt.append(int(arr[0])*60+int(arr[1]))
        mnt.sort()
        m=float("inf")
        for i in range(len(mnt)-1):
            m=min(m,mnt[i+1]-mnt[i])
        m=min(m,24*60-mnt[-1]+mnt[0])
        return m