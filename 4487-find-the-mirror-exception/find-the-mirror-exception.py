class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        
        for i in range(len(nums)):
            n=nums[i]
            reverse=0
            while n:
                flag=0
                rem=n%10
                reverse=reverse*10+rem
                n//=10
            for j in range(len(nums)):
                if reverse==nums[j]:
                    flag=1
                    break
            if flag==0:
                return nums[i]
                 
        return -1
