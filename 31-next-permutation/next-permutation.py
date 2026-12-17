class Solution(object):
    def nextPermutation(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        index=-1
        for i in range(len(nums)-2,-1,-1):
            if nums[i]<nums[i+1]:
                index=i
                break
        if index==-1:
            nums.sort()
            return
        for i in range(len(nums)-1,index,-1):
            if nums[index]<nums[i]:
                nums[i],nums[index]=nums[index],nums[i]
                break

        i=index+1
        j=len(nums)-1
        while i<j:
            nums[i],nums[j]=nums[j],nums[i]
            i+=1
            j-=1
        # return nums