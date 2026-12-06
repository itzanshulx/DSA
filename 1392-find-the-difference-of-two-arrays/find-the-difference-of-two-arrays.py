class Solution(object):
    def findDifference(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[List[int]]
        """
        res1= list(set(nums1)-set(nums2))
        res2= list(set(nums2)-set(nums1))
        return [res1,res2]