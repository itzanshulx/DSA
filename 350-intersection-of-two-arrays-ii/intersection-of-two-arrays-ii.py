class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        
        count = {}
        
        for x in nums1:
            if x in count:
                
                count[x]+=1
            else:
                count[x]=1
        ans = []
        for y in nums2:
            if y in count and count[y]>0:
                ans.append(y)
                count[y]-=1
        return ans
            
