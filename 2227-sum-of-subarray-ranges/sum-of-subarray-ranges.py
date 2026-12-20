class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        sum=0
        n=len(nums)
        for i in range(n):
            largest=nums[i]
            smallest=nums[i]
            for j in range(i+1,n):
                if nums[j]>largest:largest=nums[j]
                if nums[j]<smallest:smallest=nums[j]
                sum+=largest-smallest
        return sum