class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        nums.sort()
        res=set()
        n = len(nums)
        left,right=0,n-1
        for i in range(n):
            if i>0 and nums[i]==nums[i-1]:continue
            left=i+1
            right=n-1
            
            while left<right:
                sum=nums[i]+nums[left]+nums[right]
                if sum>0:
                    right-=1
                elif sum<0:
                    left+=1
                else:
                    res.add(tuple([nums[i],nums[left],nums[right]]))
                    left+=1
                    right-=1
        return list(res)
