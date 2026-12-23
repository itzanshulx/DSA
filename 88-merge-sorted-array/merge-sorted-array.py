class Solution(object):
    def merge(self, nums1, m, nums2, n):
        """
        :type nums1: List[int]
        :type m: int
        :type nums2: List[int]
        :type n: int
        :rtype: None Do not return anything, modify nums1 in-place instead.
        """
        res=[]
        for i in range(m):
            res.append(nums1[i])
        for j in range(n):
            res.append(nums2[j])
        res.sort()
        for i in range(m+n):
            nums1[i]=res[i]