class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        # nums1=set(nums1)
        # nums2=set(nums2)
        res=set()
        for i in range(len(nums1)):
            for j in range(len(nums2)):
                if nums1[i]==nums2[j]:
                    res.add(nums1[i])
        return list(res)