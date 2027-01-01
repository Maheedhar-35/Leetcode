class Solution(object):

  def advantageCount(self, nums1, nums2):
    """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
    nums1.sort()
    res=[]

    for num in nums2:
        left=0
        right=len(nums1)-1
        idx=-1

        while left<=right:
            mid=left+(right-left)//2

            if nums1[mid]>num:
                idx=mid 
                right=mid-1
            else:
                left=mid+1  

        if idx==-1:
            idx=0

        res.append(nums1.pop(idx))

    return res
