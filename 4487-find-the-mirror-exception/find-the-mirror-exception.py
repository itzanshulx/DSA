class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        # reverse=0        
        flag=0
        for i in range(len(nums)):
            n=nums[i]
            reverse=0
            while n:
                rem=n%10
                reverse=reverse*10+rem
                n//=10
                
            if reverse not in nums:
                return nums[i]
                 
        return -1
