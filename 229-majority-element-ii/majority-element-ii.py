class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n=len(nums)
        count1,count2=0,0
        candidate1,candidate2=0,0
        for i in range(n):
            if nums[i]==candidate1:
                count1+=1
            elif nums[i]==candidate2:
                count2+=1
            elif count1==0:
                candidate1=nums[i]
                count1+=1
            elif count2==0:
                candidate2=nums[i]
                count2+=1
            else:
                count1-=1
                count2-=1
        count1,count2=0,0
        for i in range(n):
            if candidate1==nums[i]:
                count1+=1
            elif candidate2==nums[i]:
                count2+=1
        res=[]
        
        if count1>n//3:
            res.append(candidate1)
        if count2>n//3:
            res.append(candidate2)
        return res   