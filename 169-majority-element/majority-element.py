class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        candidate,count=0,0
        n = len(nums)
        for i in range(n):
            if count==0:
                candidate=nums[i]
            if nums[i]==candidate:
                count+=1
            else:
                count-=1
        freq=0
        for i in range(n):
            if nums[i]==candidate:
                freq+=1
        if freq>n//2:
            return candidate
        return -1
                